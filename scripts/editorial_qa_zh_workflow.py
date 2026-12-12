from docx import Document
from pathlib import Path
import requests, re, time, json, shutil, zipfile

BASE=Path('/home/jianl/class3-san-jose-cleaning-demo')
SRC=BASE/'Class-4-AI-SEO-Skills-How-to-Select-and-Use-the-Workflow.docx'
OUT=BASE/'Class-4-AI-SEO-Skills-How-to-Select-and-Use-the-Workflow-ZH-CN.docx'
TMP=BASE/'Class-4-AI-SEO-Skills-How-to-Select-and-Use-the-Workflow-ZH-CN.tmp.docx'
CACHE=BASE/'scripts/.workflow_zh_cache.json'

# Editorial glossary is inserted before MT so core classroom terminology cannot drift.
GLOSS=[
('Class 4','第4课'),('Class 5','第5课'),('orchestrator','编排器'),('Orchestrator','编排器'),
('approval gates','审批关卡'),('approval gate','审批关卡'),('QA gate','QA 审批关卡'),('gates','审批关卡'),('Gates','审批关卡'),('Gate','审批关卡'),('gate','审批关卡'),
('artifacts','交付物'),('artifact','交付物'),('Artifact','交付物'),
('evidence owner','证据负责人'),('page mapper','页面映射器'),('Page mapping','页面映射'),('page mapping','页面映射'),
('claims','业务主张'),('claim','业务主张'),('Claim','业务主张'),
('WordPress draft','WordPress 草稿'),('review draft','审核草稿'),('draft','草稿'),('Draft','草稿'),
('traffic','流量'),('handoff','交接'),('conversion','转化'),('Conversion','转化'),
('keyword stuffing','关键词堆砌'),('schema','结构化数据'),('Schema','结构化数据'),
('canonical','规范链接'),('Canonical','规范链接'),('indexability','可索引性'),('Indexability','可索引性'),
('cannibalization','关键词内耗'),('Cannibalization','关键词内耗'),('crawl','抓取'),('Crawl','抓取'),
('site inventory','网站页面清单'),('inventory','页面清单'),('business brief','业务简报'),('content brief','内容简报'),
('search volume','搜索量'),('inquiry','咨询'),('qualified lead','合格线索'),('lead','线索'),
('alt text','替代文本'),('slug','slug'),('reviewer','审核人'),('Review-first','先审核'),('review-first','先审核'),
]
LOCK_RE=re.compile(r'`[^`]+`|\b(?:PASS|NEEDS REVIEW|BLOCK|CREATE|UPDATE|MERGE|AVOID|VERIFIED|NEEDS VERIFICATION|PROHIBITED|GSC|GA4|CRM|SEO|GEO|SERP|CTA|CMS|CPC|URL|HTML|JSON|Markdown|JavaScript|H1|H2|H3|H1–H3)\b|\b[\w-]+\.(?:json|md)\b|/(?:[\w-]+/)+')

def prep(s):
    # Lock identifiers before glossary substitution so skill names remain byte-for-byte intact.
    locks=[]
    def f(m):
        locks.append(m.group(0)); return f'ZZXLOCK{len(locks)-1:03d}XZZ'
    s=LOCK_RE.sub(f,s)
    for a,b in GLOSS:
        s=re.sub(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',b,s)
    return s,locks

def translate(s,session):
    if not s.strip(): return s
    q,locks=prep(s)
    for attempt in range(8):
        r=session.get('https://clients5.google.com/translate_a/t',params={'client':'dict-chrome-ex','sl':'en','tl':'zh-CN','q':q},timeout=30)
        if r.status_code==200:
            data=r.json(); z=data[0] if isinstance(data,list) and isinstance(data[0],str) else ''.join(x[0] for x in data[0])
            for i,v in enumerate(locks): z=z.replace(f'ZZXLOCK{i:03d}XZZ',v)
            # Final editorial normalization.
            fixes={'工件':'交付物','协调器':'编排器','协调者':'编排器','门户':'审批关卡','门控':'审批关卡','索赔':'业务主张','草案':'草稿','交通':'流量','转换':'转化','登陆页面':'落地页','着陆页':'落地页','站点清单':'网站页面清单','库存':'页面清单','所有者':'负责人','出版':'发布','关键词蚕食':'关键词内耗','规范':'规范链接','意图匹配':'搜索意图匹配','类别 4':'第4课','类别 5':'第5课','第 4 类':'第4课','第 5 类':'第5课','大门':'审批关卡'}
            for a,b in fixes.items(): z=z.replace(a,b)
            return z
        time.sleep(1.5*(attempt+1))
    raise RuntimeError(f'translation failed: {r.status_code} {s[:80]}')

def all_paras(doc):
    for p in doc.paragraphs: yield p
    for t in doc.tables:
        seen=set()
        for row in t.rows:
            for cell in row.cells:
                if id(cell._tc) in seen: continue
                seen.add(id(cell._tc))
                for p in cell.paragraphs: yield p

def set_text_keep_runs(p,text):
    if not p.runs:
        p.add_run(text); return
    # Keep paragraph/run properties and place complete translation in the first run.
    p.runs[0].text=text
    for r in p.runs[1:]: r.text=''

def main():
    src=Document(SRC); shutil.copy2(SRC,TMP); dst=Document(TMP)
    sp=list(all_paras(src)); dp=list(all_paras(dst))
    assert len(sp)==len(dp)
    cache=json.loads(CACHE.read_text('utf-8')) if CACHE.exists() else {}
    sess=requests.Session(); sess.headers['User-Agent']='Mozilla/5.0'
    unique=[]
    for p in sp:
        if p.text.strip() and p.text not in cache and p.text not in unique: unique.append(p.text)
    print('to translate',len(unique),'of',sum(bool(p.text.strip()) for p in sp))
    for i,s in enumerate(unique,1):
        cache[s]=translate(s,sess)
        if i%20==0:
            CACHE.write_text(json.dumps(cache,ensure_ascii=False,indent=2),'utf-8'); print(i)
        time.sleep(.06)
    CACHE.write_text(json.dumps(cache,ensure_ascii=False,indent=2),'utf-8')
    for a,b in zip(sp,dp):
        if a.text.strip(): set_text_keep_runs(b,cache[a.text])
    dst.save(TMP)
    # Structural and package validation before overwrite.
    chk=Document(TMP)
    assert len(chk.paragraphs)==189, len(chk.paragraphs)
    assert len(chk.tables)==32, len(chk.tables)
    assert zipfile.is_zipfile(TMP)
    with zipfile.ZipFile(TMP) as z:
        bad=z.testzip(); assert bad is None,bad
    cp=list(all_paras(chk))
    assert len(cp)==len(sp)
    missing=[i for i,(a,b) in enumerate(zip(sp,cp)) if a.text.strip() and not b.text.strip()]
    assert not missing,missing
    # Guard against known first-pass corruption and mistranslations.
    visible='\n'.join(p.text for p in cp)
    bad_terms=['管弦乐队','文物','艺术品','索赔','第4类','第5类','ZXQ','交通流量','Wordpress','大门']
    hits=[x for x in bad_terms if x in visible]
    assert not hits,hits
    TMP.replace(OUT)
    print(json.dumps({'paragraphs':len(chk.paragraphs),'tables':len(chk.tables),'visible_nonempty_blocks':sum(bool(p.text.strip()) for p in cp),'source_nonempty_blocks':sum(bool(p.text.strip()) for p in sp),'bad_terms':hits,'output':str(OUT)},ensure_ascii=False))
if __name__=='__main__': main()
