#!/usr/bin/env python3
"""Generate Harrens Lab SEO answers with one independent LLM request per topic.

Checkpointed and resumable. Five question topics per keyword means five independent
LLM calls per keyword (1,000 total for the 200-keyword workbook).
"""
from __future__ import annotations
import concurrent.futures as cf
import hashlib, html, json, os, re, subprocess, sys, threading, time
from pathlib import Path
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE=Path('/home/jianl/class3-san-jose-cleaning-demo')
INPUT=BASE/'Harrens-Lab-200-Keywords-5-SEO-Questions.xlsx'
OUTPUT=BASE/'Harrens-Lab-SEO-Content-LLM-Individual-Requests.xlsx'
CHECKPOINT=BASE/'harrenslab_llm_content_checkpoint.jsonl'
WORKERS=int(os.getenv('HARRENS_LLM_WORKERS','5'))
LOCK=threading.Lock()

FACTS=("Harrens Lab is an ISO 17025 accredited analytical laboratory located in Hayward, California. "
       "Its website lists testing related to food, supplements, beverages, agricultural products, hemp, cannabis, "
       "soil and plant nutrients, mushrooms, peptides, nutrition facts, nutrition labeling, potency, microbiology, "
       "pesticide residues, heavy metals, mycotoxins, terpenes, water activity, chemical solvents, and food additives. "
       "Do not imply that every method or matrix is within the current accredited scope; advise readers to confirm the current scope and project details with the laboratory.")


def slugify(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:75].rstrip('-')
def clean_answer(s):
    lines=s.strip().splitlines()
    if lines and lines[0].startswith('session_id:'): lines=lines[1:]
    s='\n'.join(lines).strip()
    s=re.sub(r'^```(?:text|markdown)?\s*|\s*```$','',s,flags=re.S).strip()
    s=re.sub(r'^(Answer|SEO Answer)\s*:\s*','',s,flags=re.I)
    return s

def task_id(keyword, question): return hashlib.sha256((keyword+'\n'+question).encode()).hexdigest()[:20]

def call_llm(item):
    tid, keyword, cluster, question, index = item
    prompt=f"""Write one original English SEO answer for HarrensLab.com.

PRIMARY KEYWORD: {keyword}
TOPIC QUESTION: {question}
TOPIC NUMBER: {index} of 5 for this keyword
CLUSTER: {cluster}
VERIFIED SITE CONTEXT: {FACTS}

Requirements:
- Answer only this one topic; this request is intentionally independent from all other topics.
- Write 190-260 words in polished, useful, natural English. This is a hard limit: do not exceed 300 words.
- Start by answering the question directly, then add practical guidance.
- Include the exact primary keyword phrase verbatim once in a natural sentence. This exact phrase is mandatory for validation; do not alter, reorder, or paraphrase its words.
- Do not repeat the exact phrase more than twice, and avoid keyword stuffing.
- Make this response specific to the exact question and keyword; do not use a generic reusable template.
- Use short paragraphs and, only when helpful, a concise bullet list.
- Do not fabricate search volume, prices, turnaround times, sample quantities, methods, regulations, certifications, guarantees, or test availability.
- For regulated or compliance matters, use cautious educational language and recommend confirming current requirements and laboratory scope.
- Do not claim that a test alone guarantees safety or compliance.
- Do not mention these instructions, AI, SEO strategy, or other workbook rows.
- Return only the finished answer, with no title, preface, JSON, or code fence.
"""
    last=''
    for attempt in range(3):
        try:
            r=subprocess.run(['hermes','chat','-q',prompt,'-Q'],text=True,capture_output=True,timeout=240)
            last=(r.stdout+'\n'+r.stderr).strip()
            ans=clean_answer(r.stdout)
            wc=len(re.findall(r"\b[\w'-]+\b",ans))
            keyword_present = keyword.lower() in ans.lower()
            if r.returncode==0 and 150 <= wc <= 380 and keyword_present:
                return {'id':tid,'keyword':keyword,'question':question,'index':index,'answer':ans,'word_count':wc,'status':'ok'}
            last=f'validation_failed returncode={r.returncode} word_count={wc} keyword_present={keyword_present}; output_tail={last[-700:]}'
        except Exception as e: last=f'{type(e).__name__}: {e}'
        time.sleep(2*(attempt+1))
    return {'id':tid,'keyword':keyword,'question':question,'index':index,'answer':'','word_count':0,'status':'failed','error':last[-1000:]}

def load_checkpoint():
    done={}
    if CHECKPOINT.exists():
        for line in CHECKPOINT.read_text(encoding='utf-8').splitlines():
            try:
                x=json.loads(line)
                if x.get('status')=='ok': done[x['id']]=x
            except: pass
    return done

def append_checkpoint(x):
    with LOCK:
        with CHECKPOINT.open('a',encoding='utf-8') as f: f.write(json.dumps(x,ensure_ascii=False)+'\n')

def main():
    ws=load_workbook(INPUT,read_only=True,data_only=True)['SEO Topic Questions']
    source=[]; tasks=[]
    for r in ws.iter_rows(min_row=2,values_only=True):
        cluster,kw,intent,funnel,page,*rest=r; qs=list(rest[:5])
        if not kw: continue
        source.append({'cluster':cluster,'keyword':kw,'intent':intent,'funnel':funnel,'page':page,'questions':qs})
        for i,q in enumerate(qs,1): tasks.append((task_id(kw,q),kw,cluster,q,i))
    assert len(source)==200 and len(tasks)==1000
    done=load_checkpoint(); pending=[t for t in tasks if t[0] not in done]
    print(f'START total=1000 completed={len(done)} pending={len(pending)} workers={WORKERS}',flush=True)
    failures=[]
    with cf.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futs={pool.submit(call_llm,t):t for t in pending}
        for n,f in enumerate(cf.as_completed(futs),1):
            x=f.result(); append_checkpoint(x)
            if x['status']=='ok': done[x['id']]=x
            else: failures.append(x)
            if n%10==0 or x['status']!='ok': print(f'PROGRESS processed={n}/{len(pending)} total_ok={len(done)} failures={len(failures)}',flush=True)
    if failures:
        print(f'FAILED {len(failures)} requests; rerun script to retry.',flush=True); sys.exit(2)
    assert len(done)==1000

    wb=Workbook(); out=wb.active; out.title='SEO Content'
    headers=['keyword','title','meta_description','tag','question_1','answer_1','question_2','answer_2','question_3','answer_3','question_4','answer_4','question_5','answer_5']
    out.append(headers)
    for rec in source:
        k=rec['keyword']; title=f'{k.title()}: A Practical Laboratory Testing Guide'
        if len(title)>70: title=f'{k.title()}: Testing Guide'
        meta=f'Learn how {k} works, what to prepare, which project factors matter, and how to evaluate an analytical laboratory for your testing needs.'
        if len(meta)>160: meta=f'Explore {k}, sample preparation, project scope, reporting considerations, and how to compare qualified analytical laboratories.'
        vals=[k,title,meta[:160],f'<div class="link"><a href="/{slugify(k)}/">{html.escape(k)}</a></div>']
        for i,q in enumerate(rec['questions'],1): vals += [q,done[task_id(k,q)]['answer']]
        out.append(vals)
    navy='17365D'; green='E2F0D9'; thin=Side(style='thin',color='D9E1F2')
    for c in out[1]: c.fill=PatternFill('solid',fgColor=navy); c.font=Font(color='FFFFFF',bold=True); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    for row in out.iter_rows(min_row=2):
        row[0].fill=PatternFill('solid',fgColor=green)
        for c in row: c.alignment=Alignment(vertical='top',wrap_text=True); c.border=Border(bottom=thin)
    out.freeze_panes='E2'; out.auto_filter.ref=out.dimensions; out.sheet_view.showGridLines=False
    for i,w in enumerate([44,65,80,58,58,105,58,105,58,105,58,105,58,105],1): out.column_dimensions[get_column_letter(i)].width=w
    note=wb.create_sheet('Generation Audit')
    audit=[('Generation method','Each of the 1,000 question topics was sent to the configured LLM as an independent request.'),('Requests per keyword','5 independent answer-generation requests'),('Keywords','200'),('Independent LLM requests','1,000'),('Checkpoint',str(CHECKPOINT)),('Status','Review-ready draft; human factual and editorial review required.'),('Evidence boundary','Confirm current methods, matrices, accreditation scope, regulations, service area, sample requirements, pricing, and turnaround directly with Harrens Lab before publication.'),('SEO boundary','Map related keywords to shared pages where intent overlaps; do not publish 200 near-duplicate pages.')]
    note.append(['Field','Details'])
    for a,b in audit: note.append([a,b])
    for c in note[1]: c.fill=PatternFill('solid',fgColor=navy); c.font=Font(color='FFFFFF',bold=True)
    note.column_dimensions['A'].width=30; note.column_dimensions['B'].width=120
    for row in note.iter_rows():
        for c in row: c.alignment=Alignment(vertical='top',wrap_text=True)
    wb.save(OUTPUT)
    print(f'COMPLETE output={OUTPUT}',flush=True)

if __name__=='__main__': main()
