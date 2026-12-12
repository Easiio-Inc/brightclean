#!/usr/bin/env python3
"""Generate five keyword-specific SEO topics with one independent LLM request per keyword."""
from __future__ import annotations
import concurrent.futures as cf
import json, os, re, subprocess, sys, threading, time
from pathlib import Path
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE=Path('/home/jianl/class3-san-jose-cleaning-demo')
INPUT=BASE/'Harrens-Lab-200-Keywords-5-SEO-Questions.xlsx'
OUTPUT=BASE/'Harrens-Lab-200-Keywords-LLM-Matched-Topics.xlsx'
CHECKPOINT=BASE/'harrenslab_keyword_specific_topics_checkpoint.jsonl'
WORKERS=int(os.getenv('HARRENS_TOPIC_WORKERS','6'))
LOCK=threading.Lock()
FACTS=("Harrens Lab is an ISO 17025 accredited analytical laboratory in Hayward, California. Its website lists work related to food, supplements, beverages, agricultural products, hemp, cannabis, soil and plant nutrients, mushrooms, peptides, nutrition facts and labeling, potency, microbiology, pesticide residues, heavy metals, mycotoxins, terpenes, water activity, chemical solvents, and food additives. Do not imply that every method or matrix is in its current accredited scope.")

def clean_json(text):
    text=text.strip()
    text=re.sub(r'^```(?:json)?\s*|\s*```$','',text,flags=re.S|re.I).strip()
    start=text.find('{'); end=text.rfind('}')
    if start<0 or end<start: raise ValueError('No JSON object returned')
    return json.loads(text[start:end+1])

def validate(obj, keyword):
    topics=obj.get('topics') if isinstance(obj,dict) else None
    if not isinstance(topics,list) or len(topics)!=5: raise ValueError('Expected exactly five topics')
    out=[]
    for t in topics:
        if not isinstance(t,str): raise ValueError('Topic is not text')
        t=' '.join(t.split()).strip()
        if not 8 <= len(t.split()) <= 24: raise ValueError(f'Bad topic length: {t}')
        if not t.endswith('?'): raise ValueError(f'Topic must be a question: {t}')
        out.append(t)
    if len({x.lower() for x in out})!=5: raise ValueError('Duplicate topics within keyword')
    # Avoid accepting a generic five-question skeleton.
    starts=[re.sub(r'[^a-z ]','',x.lower()).split()[:3] for x in out]
    if len({tuple(x) for x in starts})<3: raise ValueError('Insufficiently varied topic angles')
    return out

def generate(row):
    cluster,keyword,intent,funnel,page_type=row[:5]
    prompt=f'''Create exactly five distinct SEO topic questions for one keyword. This is an independent request; do not assume or imitate topics for any other keyword.

KEYWORD: {keyword}
CLUSTER: {cluster}
SEARCH INTENT: {intent}
FUNNEL STAGE: {funnel}
SUGGESTED PAGE TYPE: {page_type}
VERIFIED BUSINESS CONTEXT: {FACTS}

Choose the five best topics specifically for this keyword. Infer what makes the keyword distinctive: product or matrix, analyte, testing goal, audience, workflow stage, decision need, local modifier, or commercial intent. A local keyword should include genuinely useful local-selection or logistics angles; a product keyword should focus on that product; an analyte keyword should focus on that analyte; a buyer-intent keyword should help the buyer decide or act.

Rules:
- Do not reuse a fixed five-question template such as definition / benefits / samples / price / choosing a lab.
- Vary the information need and sentence construction across the five topics.
- Make every topic meaningfully tied to this exact keyword, not merely by inserting the phrase.
- Cover complementary angles appropriate to the keyword; do not ask five versions of the same question.
- Do not invent methods, prices, turnaround times, sample quantities, regulations, or accreditation scope.
- Each question must be 8-24 words and end with a question mark.
- Return only JSON in this exact shape: {{"topics":["...?"]}} with exactly five strings.
'''
    last=''
    for attempt in range(4):
        try:
            r=subprocess.run(['hermes','chat','-q',prompt,'-Q'],capture_output=True,text=True,timeout=240)
            last=(r.stdout+'\n'+r.stderr).strip()
            if r.returncode==0:
                topics=validate(clean_json(r.stdout),keyword)
                return {'keyword':keyword,'topics':topics,'status':'ok'}
        except Exception as e: last=f'{type(e).__name__}: {e}; output={last[-500:]}'
        time.sleep(2*(attempt+1))
    return {'keyword':keyword,'topics':[],'status':'failed','error':last[-1000:]}

def load_done():
    done={}
    if CHECKPOINT.exists():
        for line in CHECKPOINT.read_text(encoding='utf-8').splitlines():
            try:
                x=json.loads(line)
                if x.get('status')=='ok': done[x['keyword']]=x
            except Exception: pass
    return done

def append(x):
    with LOCK:
        with CHECKPOINT.open('a',encoding='utf-8') as f: f.write(json.dumps(x,ensure_ascii=False)+'\n')

def main():
    src=load_workbook(INPUT,read_only=True,data_only=True)['SEO Topic Questions']
    rows=[r for r in src.iter_rows(min_row=2,values_only=True) if r[1]]
    assert len(rows)==200 and len({r[1] for r in rows})==200
    done=load_done(); pending=[r for r in rows if r[1] not in done]
    print(f'START keywords=200 completed={len(done)} pending={len(pending)} workers={WORKERS}',flush=True)
    failures=[]
    with cf.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        futs={pool.submit(generate,r):r for r in pending}
        for n,fut in enumerate(cf.as_completed(futs),1):
            x=fut.result(); append(x)
            if x['status']=='ok': done[x['keyword']]=x
            else: failures.append(x)
            if n%10==0 or x['status']!='ok': print(f'PROGRESS {n}/{len(pending)} ok={len(done)} failures={len(failures)}',flush=True)
    if failures:
        print(f'FAILED {len(failures)} keywords; rerun to retry.',flush=True); sys.exit(2)
    assert len(done)==200
    wb=Workbook(); ws=wb.active; ws.title='SEO Topic Questions'
    headers=['Cluster','Keyword','Search Intent','Funnel Stage','Suggested Page Type','Topic 1','Topic 2','Topic 3','Topic 4','Topic 5','Review Status']
    ws.append(headers)
    for r in rows:
        topics=done[r[1]]['topics']
        ws.append(list(r[:5])+topics+['LLM matched — human review required'])
    navy='17365D'; green='E2F0D9'; thin=Side(style='thin',color='D9E1F2')
    for c in ws[1]: c.fill=PatternFill('solid',fgColor=navy); c.font=Font(color='FFFFFF',bold=True); c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        row[1].fill=PatternFill('solid',fgColor=green)
        for c in row: c.alignment=Alignment(vertical='top',wrap_text=True); c.border=Border(bottom=thin)
    ws.freeze_panes='F2'; ws.auto_filter.ref=ws.dimensions; ws.sheet_view.showGridLines=False
    for i,w in enumerate([28,48,25,18,38,60,60,60,60,60,30],1): ws.column_dimensions[get_column_letter(i)].width=w
    audit=wb.create_sheet('Generation Audit')
    audit.append(['Field','Details'])
    audit_rows=[
      ('Method','Each keyword was sent to the configured LLM in its own independent request.'),
      ('Independent requests','200 keyword-level requests'),
      ('Topics per keyword','5 distinct, keyword-matched topic questions'),
      ('Selection basis','Keyword modifier, matrix/product, analyte, audience, geography, search intent, funnel stage, and page type'),
      ('Guardrail','No fixed definition/benefit/sample/price/lab-selection template; human SEO and factual review remains required.'),
      ('Evidence boundary','Confirm methods, matrices, accredited scope, regulations, sample requirements, pricing, and turnaround with Harrens Lab before publication.')]
    for x in audit_rows: audit.append(x)
    for c in audit[1]: c.fill=PatternFill('solid',fgColor=navy); c.font=Font(color='FFFFFF',bold=True)
    audit.column_dimensions['A'].width=28; audit.column_dimensions['B'].width=120
    for row in audit.iter_rows():
        for c in row: c.alignment=Alignment(vertical='top',wrap_text=True)
    wb.save(OUTPUT)
    print(f'COMPLETE output={OUTPUT}',flush=True)
if __name__=='__main__': main()
