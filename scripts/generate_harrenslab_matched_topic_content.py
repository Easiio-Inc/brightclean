#!/usr/bin/env python3
"""Generate Harrens Lab content: one independent LLM call per approved keyword-specific topic."""
from __future__ import annotations
import concurrent.futures as cf
import hashlib, html, json, os, re, subprocess, sys, threading, time
from pathlib import Path
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE=Path('/home/jianl/class3-san-jose-cleaning-demo')
INPUT=BASE/'Harrens-Lab-200-Keywords-LLM-Matched-Topics.xlsx'
OUTPUT=BASE/'Harrens-Lab-SEO-Content-200-Keywords-1000-Matched-Topics.xlsx'
CHECKPOINT=BASE/'harrenslab_matched_topic_content_checkpoint.jsonl'
WORKERS=int(os.getenv('HARRENS_CONTENT_WORKERS','8'))
LOCK=threading.Lock()
FACTS=("Harrens Lab is an ISO 17025 accredited analytical laboratory located in Hayward, California. "
       "Its website lists testing related to food, supplements, beverages, agricultural products, hemp, cannabis, "
       "soil and plant nutrients, mushrooms, peptides, nutrition facts, nutrition labeling, potency, microbiology, "
       "pesticide residues, heavy metals, mycotoxins, terpenes, water activity, chemical solvents, and food additives. "
       "Do not imply that every method, analyte, service, or matrix is within the current accredited scope. Advise readers "
       "to confirm current scope, method suitability, project requirements, and service availability with the laboratory.")

def slugify(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:75].rstrip('-')
def task_id(keyword,topic): return hashlib.sha256((keyword+'\n'+topic).encode()).hexdigest()[:24]
def clean_answer(s):
    lines=s.strip().splitlines()
    if lines and lines[0].startswith('session_id:'): lines=lines[1:]
    s='\n'.join(lines).strip()
    s=re.sub(r'^```(?:text|markdown)?\s*|\s*```$','',s,flags=re.S|re.I).strip()
    s=re.sub(r'^(Answer|SEO Answer)\s*:\s*','',s,flags=re.I)
    return s

def call_llm(item):
    tid,keyword,cluster,intent,funnel,page_type,topic,index=item
    prompt=f'''Write one original English content section for HarrensLab.com.

PRIMARY KEYWORD: {keyword}
APPROVED TOPIC QUESTION: {topic}
TOPIC NUMBER: {index} of 5 for this keyword
CLUSTER: {cluster}
SEARCH INTENT: {intent}
FUNNEL STAGE: {funnel}
PAGE TYPE: {page_type}
VERIFIED SITE CONTEXT: {FACTS}

Requirements:
- Answer only this one approved topic. This request is independent from every other topic and contains no other workbook topics.
- Write 210-300 words of polished, practical, natural English; hard maximum 340 words.
- Answer the exact question directly, then provide useful topic-specific guidance.
- Do not begin with a one-word or standalone “Yes,” “No,” “Yes.” or “No.” opening; begin with a topic-specific substantive sentence.
- Include the exact primary keyword phrase verbatim once in a natural sentence; do not alter or reorder it.
- Do not repeat the exact phrase more than twice and do not keyword-stuff.
- Match the keyword's actual modifier, audience, product, matrix, analyte, geography, search intent, and funnel stage where applicable.
- Do not use a generic reusable article template. Vary the structure according to this topic.
- Use short paragraphs and a concise list only when it improves clarity.
- Do not fabricate prices, turnaround times, sample quantities, methods, reporting limits, regulations, certifications, guarantees, or test availability.
- Do not claim that testing alone guarantees safety, quality, legality, or compliance.
- For regulated matters, use cautious educational wording and recommend confirming current requirements and accredited scope.
- Do not mention AI, SEO strategy, prompts, generation instructions, spreadsheets, or other topics.
- Return only the finished answer, without a title, preface, JSON, or code fence.
'''
    last=''
    for attempt in range(4):
        try:
            r=subprocess.run(['hermes','chat','-q',prompt,'-Q'],text=True,capture_output=True,timeout=240)
            ans=clean_answer(r.stdout); wc=len(re.findall(r"\b[\w'-]+\b",ans)); exact=keyword.lower() in ans.lower()
            bad_opening=bool(re.match(r'^\s*(?:yes|no)[.!?]\s+',ans,flags=re.I))
            if r.returncode==0 and 170<=wc<=380 and exact and not bad_opening:
                return {'id':tid,'keyword':keyword,'topic':topic,'index':index,'answer':ans,'word_count':wc,'status':'ok'}
            last=f'validation_failed returncode={r.returncode} word_count={wc} keyword_present={exact} bad_opening={bad_opening}; output_tail={(r.stdout+r.stderr)[-700:]}'
        except Exception as e: last=f'{type(e).__name__}: {e}'
        time.sleep(2*(attempt+1))
    return {'id':tid,'keyword':keyword,'topic':topic,'index':index,'answer':'','word_count':0,'status':'failed','error':last[-1000:]}

def load_done():
    done={}
    if CHECKPOINT.exists():
        for line in CHECKPOINT.read_text(encoding='utf-8').splitlines():
            try:
                x=json.loads(line)
                if x.get('status')=='ok': done[x['id']]=x
            except Exception: pass
    return done

def append(x):
    with LOCK:
        with CHECKPOINT.open('a',encoding='utf-8') as f: f.write(json.dumps(x,ensure_ascii=False)+'\n')

def main():
    src=load_workbook(INPUT,read_only=True,data_only=True)['SEO Topic Questions']
    source=[]; tasks=[]
    for r in src.iter_rows(min_row=2,values_only=True):
        cluster,kw,intent,funnel,page_type,*rest=r
        if not kw: continue
        topics=list(rest[:5]); source.append({'cluster':cluster,'keyword':kw,'intent':intent,'funnel':funnel,'page_type':page_type,'topics':topics})
        for i,t in enumerate(topics,1): tasks.append((task_id(kw,t),kw,cluster,intent,funnel,page_type,t,i))
    assert len(source)==200 and len(tasks)==1000 and len({x[0] for x in tasks})==1000
    done=load_done(); pending=[x for x in tasks if x[0] not in done]
    print(f'START total=1000 completed={len(done)} pending={len(pending)} workers={WORKERS}',flush=True)
    failures=[]
    with cf.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futs={pool.submit(call_llm,t):t for t in pending}
        for n,f in enumerate(cf.as_completed(futs),1):
            x=f.result(); append(x)
            if x['status']=='ok': done[x['id']]=x
            else: failures.append(x)
            if n%10==0 or x['status']!='ok': print(f'PROGRESS {n}/{len(pending)} total_ok={len(done)} failures={len(failures)}',flush=True)
    if failures:
        print(f'FAILED {len(failures)} requests; rerun to retry.',flush=True); sys.exit(2)
    assert len(done)==1000
    wb=Workbook(); ws=wb.active; ws.title='SEO Content'
    headers=['keyword','title','meta_description','tag','topic_1','content_1','topic_2','content_2','topic_3','content_3','topic_4','content_4','topic_5','content_5']
    ws.append(headers)
    for rec in source:
        kw=rec['keyword']; title=f'{kw.title()}: A Practical Laboratory Testing Guide'
        if len(title)>70: title=f'{kw.title()}: Laboratory Testing Guide'
        meta=f'Explore {kw}, including product-specific testing goals, project planning, laboratory selection, and questions to confirm before submitting samples.'
        if len(meta)>160: meta=f'Learn about {kw}, testing goals, project preparation, and questions to confirm with a qualified analytical laboratory.'
        vals=[kw,title,meta[:160],f'<div class="link"><a href="/{slugify(kw)}/">{html.escape(kw)}</a></div>']
        for i,t in enumerate(rec['topics'],1): vals += [t,done[task_id(kw,t)]['answer']]
        ws.append(vals)
    navy='17365D'; green='E2F0D9'; thin=Side(style='thin',color='D9E1F2')
    for c in ws[1]: c.fill=PatternFill('solid',fgColor=navy); c.font=Font(color='FFFFFF',bold=True); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        row[0].fill=PatternFill('solid',fgColor=green)
        for c in row: c.alignment=Alignment(vertical='top',wrap_text=True); c.border=Border(bottom=thin)
    ws.freeze_panes='E2'; ws.auto_filter.ref=ws.dimensions; ws.sheet_view.showGridLines=False
    for i,w in enumerate([44,68,82,58,62,108,62,108,62,108,62,108,62,108],1): ws.column_dimensions[get_column_letter(i)].width=w
    audit=wb.create_sheet('Generation Audit'); audit.append(['Field','Details'])
    rows=[('Topic source',str(INPUT)),('Generation method','Each of the 1,000 approved keyword-specific topics was sent to the configured LLM as a separate independent request.'),('Keywords','200'),('Topics per keyword','5'),('Independent content requests','1,000'),('Status','Review-ready draft; human factual, legal, regulatory, and editorial review required.'),('Evidence boundary','Confirm current methods, matrices, analytes, accredited scope, regulations, reporting limits, service availability, sample requirements, pricing, and turnaround directly with Harrens Lab before publication.'),('SEO boundary','Avoid publishing overlapping pages where search intent is substantially the same; map related keywords to coherent pages.')]
    for x in rows: audit.append(x)
    for c in audit[1]: c.fill=PatternFill('solid',fgColor=navy); c.font=Font(color='FFFFFF',bold=True)
    audit.column_dimensions['A'].width=30; audit.column_dimensions['B'].width=125
    for row in audit.iter_rows():
        for c in row: c.alignment=Alignment(vertical='top',wrap_text=True)
    wb.save(OUTPUT); print(f'COMPLETE output={OUTPUT}',flush=True)
if __name__=='__main__': main()
