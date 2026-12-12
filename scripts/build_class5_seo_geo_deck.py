from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR
from pathlib import Path

OUT=Path('/home/jianl/class3-san-jose-cleaning-demo/Class05_AI_SEO_Local_SEO_GEO_Tools.pptx')
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
BLANK=prs.slide_layouts[6]
NAVY='071426'; NAVY2='0D2238'; PANEL='102B46'; PANEL2='153754'; WHITE='F5FAFF'; MUTED='A8BCD0'; CYAN='20D6E8'; BLUE='4E8CFF'; MINT='44E0A1'; PURPLE='A77BF3'; AMBER='FFBF5A'; RED='FF6B6B'; INK='0A1727'; LIGHT='EDF5FA'
FONT='Microsoft YaHei'; MONO='Consolas'
def C(x): return RGBColor.from_string(x)
def rect(slide,x,y,w,h,fill,rad=True,line=None,lw=1):
    sh=slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rad else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb=C(fill); sh.line.color.rgb=C(line or fill); sh.line.width=Pt(lw); return sh
def line(slide,x1,y1,x2,y2,color=CYAN,width=2):
    sh=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x1), Inches(y1), Inches(max(.01,x2-x1)), Inches(max(.01,y2-y1)))
    sh.fill.solid(); sh.fill.fore_color.rgb=C(color); sh.line.fill.background(); return sh
def tx(slide,text,x,y,w,h,size=18,color=WHITE,bold=False,align=PP_ALIGN.LEFT,font=FONT,margin=.04,valign=MSO_ANCHOR.TOP):
    box=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf=box.text_frame; tf.clear(); tf.margin_left=tf.margin_right=Inches(margin); tf.margin_top=tf.margin_bottom=Inches(margin); tf.vertical_anchor=valign
    p=tf.paragraphs[0]; p.text=text; p.alignment=align
    for r in p.runs: r.font.name=font; r.font.size=Pt(size); r.font.bold=bold; r.font.color.rgb=C(color)
    return box
def rich(slide,lines,x,y,w,h,size=15,color=WHITE,bullet=True,gap=6):
    box=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf=box.text_frame; tf.clear(); tf.margin_left=tf.margin_right=Inches(.08); tf.margin_top=tf.margin_bottom=Inches(.05)
    for i,s in enumerate(lines):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.text=('•  '+s if bullet else s); p.space_after=Pt(gap); p.line_spacing=1.08
        for r in p.runs: r.font.name=FONT; r.font.size=Pt(size); r.font.color.rgb=C(color)
    return box
def base(section='CLASS 05',num=1,total=25,dark=True):
    s=prs.slides.add_slide(BLANK); bg=s.background.fill; bg.solid(); bg.fore_color.rgb=C(NAVY if dark else LIGHT)
    # signal rail + coordinate corner
    rect(s,.34,.42,.08,6.65,CYAN,False); tx(s,section,.58,.32,2.6,.3,10,CYAN,True)
    tx(s,f'{num:02d} / {total:02d}',11.5,.32,1.2,.3,10,MUTED if dark else PANEL2,True,PP_ALIGN.RIGHT,MONO)
    return s
def title(s,kicker,headline,sub=None,dark=True):
    tx(s,kicker.upper(),.72,.78,5.5,.28,11,CYAN,True,font=MONO)
    tx(s,headline,.72,1.13,11.65,.78,30,WHITE if dark else INK,True)
    if sub: tx(s,sub,.74,1.94,11.3,.5,14,MUTED if dark else PANEL2)
def chip(s,text,x,y,color=CYAN,w=1.55):
    rect(s,x,y,w,.38,color,True); tx(s,text,x+.05,y+.06,w-.1,.24,10,NAVY,True,PP_ALIGN.CENTER)
def card(s,x,y,w,h,head,body,accent=CYAN,number=None):
    rect(s,x,y,w,h,PANEL,True,line='1E4767')
    if number: tx(s,number,x+.22,y+.18,.52,.4,18,accent,True,font=MONO)
    tx(s,head,x+.22,y+.25+(0.36 if number else 0),w-.44,.4,16,WHITE,True)
    if isinstance(body,list): rich(s,body,x+.18,y+.78+(0.28 if number else 0),w-.36,h-.95-(0.28 if number else 0),13,MUTED,True,5)
    else: tx(s,body,x+.22,y+.82+(0.28 if number else 0),w-.44,h-1.0-(0.28 if number else 0),12,MUTED)
    rect(s,x,y,.07,h,accent,False)
def notes(slide,text):
    try:
        ns=slide.notes_slide
        for ph in ns.placeholders:
            if ph.placeholder_format.idx==3:
                ph.text_frame.text=text; break
    except Exception: pass

def slide1():
    s=base('AI SOLO COMPANY BOOTCAMP',1); tx(s,'CLASS 05 / MODULE 02',.78,.8,4,.32,12,CYAN,True,font=MONO)
    tx(s,'AI SEO',.75,1.42,5.2,.75,42,WHITE,True); tx(s,'Local SEO × GEO × SEO Tools',.78,2.18,10.5,.55,25,MINT,True)
    tx(s,'从「被搜索」到「被 AI 引用」的可验证增长系统',.8,2.96,10.7,.48,18,MUTED)
    for i,(a,b,c) in enumerate([('SEO','被发现',BLUE),('LOCAL','被附近客户选择',MINT),('GEO','被 AI 理解与引用',PURPLE),('TOOLS','可审核地执行',AMBER)]):
        x=.8+i*3.02; rect(s,x,4.15,2.7,1.35,PANEL,True,line=c); tx(s,a,x+.2,4.38,2.3,.28,13,c,True,font=MONO); tx(s,b,x+.2,4.78,2.3,.42,15,WHITE,True)
    chip(s,'2.5 HOURS',.8,6.25,CYAN,1.55); chip(s,'INTERMEDIATE',2.55,6.25,MINT,1.7); chip(s,'25 SLIDES',4.45,6.25,PURPLE,1.55)
    notes(s,'开场：用户同时在 Google、Maps、ChatGPT、Gemini 与 Perplexity 寻找答案。本课不是教“批量写博客”，而是建立可验证、可审核、可持续改进的增长系统。')
def slide2():
    s=base('COURSE POSITIONING',2); title(s,'Lesson 05 · Module 02','Class 5 在整个实战营的位置','智能获客与流量：承接网站基础，连接内容、线索与转化')
    stages=[('01–04','后台基础','财务 · 合规 · WebMCP · 视觉',BLUE),('05','本课','SEO · Local · GEO · Tools',CYAN),('06–07','内容放大','GEO 深化 · 短视频矩阵',PURPLE),('08–13','自动化与变现','Agent · 本地服务 · 咨询',MINT)]
    for i,(n,h,b,c) in enumerate(stages):
        x=.83+i*3.04; card(s,x,3.0,2.72,2.1,h,[n,b],c)
    tx(s,'课程原则：先建立证据与页面地图，再生成内容；先审核，再发布。',.85,5.55,11.2,.45,17,WHITE,True)
    notes(s,'说明课程调整：旧大纲把 AI SEO 与 GEO 分成第 5、6 课；本版本将基础 SEO、Local SEO、GEO 和工具工作流统一到 Class 5，便于学生完成闭环。')
def slide3():
    s=base('OBJECTIVES',3); title(s,'Outcomes','今天学会 6 件事，带走 5 个成果')
    left=['区分 SEO / Local SEO / GEO','识别技术与内容机会','把关键词映射到正确页面','创建证据约束的 Content Brief','使用 SEO Workspace 完成审核流程','建立 30 天监测节奏']
    right=['1 份 SEO/GEO 机会清单','1 张 Keyword-to-Page Map','1 份 Content Brief','1 个 review-ready draft / 优化方案','1 份 30 天监测计划']
    card(s,.8,2.55,5.75,3.55,'你会掌握',left,CYAN,'A'); card(s,6.8,2.55,5.55,3.55,'课堂交付物',right,MINT,'B')
    notes(s,'让学生从一开始就知道最终交付物。教师应强调：所有输出都是 review-ready，不是自动发布。')
def slide4():
    s=base('SEARCH SYSTEM',4); title(s,'One System','SEO、Local SEO、GEO：不是三套孤岛')
    items=[('SEO','网页被抓取、理解、匹配查询','排名 · 展示 · 点击',BLUE),('LOCAL SEO','本地客户发现地点与服务区域','Maps · 电话 · 路线 · 预约',MINT),('GEO','内容被生成式系统理解与抽取','提及 · 引用 · 答案覆盖',PURPLE)]
    for i,(h,b,m,c) in enumerate(items):
        x=.82+i*4.05; card(s,x,2.55,3.7,2.7,h,[b,m],c,f'0{i+1}')
    tx(s,'共同地基',.85,5.65,1.5,.34,13,AMBER,True); tx(s,'清晰实体  ·  可验证信息  ·  可访问页面  ·  一致品牌  ·  有用内容',2.25,5.63,9.7,.4,16,WHITE,True)
    notes(s,'GEO 不是 SEO 的替代品，而是建立在技术可访问性、内容质量和实体一致性之上的增强层。')
def slide5():
    s=base('SEO vs GEO',5); title(s,'Comparison','SEO 争取可见性，GEO 争取被采用')
    cols=[('维度','主要界面','内容单位','典型信号','常见风险'),('SEO','搜索结果页','页面 × 查询','展示 / 点击 / CTR / Position','抓取、重复、意图错配'),('GEO','AI 生成答案','事实 × 答案块','可观察提及 / 引用 / 准确性','忽略、误解、缺少证据')]
    widths=[2.1,4.6,4.6]; xs=[.8,2.95,7.65]
    for c in range(3):
        rect(s,xs[c],2.45,widths[c],.55,CYAN if c==0 else PANEL2,True); tx(s,cols[c][0],xs[c]+.12,2.59,widths[c]-.24,.24,14,NAVY if c==0 else WHITE,True)
        for r in range(1,5):
            rect(s,xs[c],3.06+(r-1)*.7,widths[c],.62,PANEL if r%2 else NAVY2,False,line='1E4767'); tx(s,cols[c][r],xs[c]+.12,3.2+(r-1)*.7,widths[c]-.24,.3,12,WHITE if c else MUTED,c==0)
    tx(s,'注意：AI 提及不是稳定排名；不同模型、时间和提示可能产生不同结果。',.83,6.15,11.6,.4,14,AMBER,True)
    notes(s,'不要承诺“保证被 AI 引用”。GEO 的衡量必须记录模型、日期、提示和来源。')
def slide6():
    s=base('LOCAL SEO',6); title(s,'Near-me Intent','Local SEO：离购买最近的搜索入口')
    card(s,.8,2.55,3.55,3.2,'用户信号',['附近 / 城市名','营业时间 / 路线','上门服务 / 服务区域','评价 / 电话 / 预约'],MINT,'01')
    card(s,4.6,2.55,3.55,3.2,'核心资产',['Google Business Profile','地点页 / 服务区域页','一致的 NAP 与营业信息','真实案例、评价与 FAQ'],CYAN,'02')
    card(s,8.4,2.55,3.85,3.2,'红线',['不虚构办公地址','不批量复制城市页','不伪造评价或营业信息','服务区域必须真实'],RED,'03')
    notes(s,'对比“办公室清洁”和“圣何塞办公室清洁”。服务区域企业不能虚构多个门店。')
def slide7():
    s=base('INTENT FUNNEL',7); title(s,'Query → Page','一个查询，应该进入哪类页面？')
    levels=[('AWARENESS','教程 · 定义 · 问答','了解问题',BLUE),('CONSIDERATION','比较 · 方案 · 案例','评估选择',PURPLE),('DECISION','服务 · 地点 · 预约','采取行动',MINT),('TRUST','关于 · 专家 · 资质','降低风险',AMBER)]
    for i,(a,b,c,d) in enumerate(levels):
        y=2.45+i*.9; rect(s,.9,y,11.3,.68,PANEL,True,line=d); tx(s,a,1.15,y+.17,2.1,.25,12,d,True,font=MONO); tx(s,b,3.25,y+.16,4.2,.3,15,WHITE,True); tx(s,c,8.7,y+.16,2.6,.3,14,MUTED,False,PP_ALIGN.RIGHT)
    tx(s,'页面规则：一个主要意图 + 一个主要下一步；避免多页争夺同一任务。',.92,6.2,11.2,.4,15,CYAN,True)
    notes(s,'让学生标注自己网站最缺的漏斗层。强调 Intent Before Content。')
def slide8():
    s=base('AI-FRIENDLY CONTENT',8); title(s,'Human First, Machine Clear','AI-friendly ≠ 为机器人写作')
    card(s,.8,2.5,5.65,3.6,'更容易理解与抽取',['开头直接回答核心问题','清晰 H1 / H2 / H3 层级','短段落、列表、表格、定义','主体 / 地区 / 条件 / 日期明确','事实与来源可追溯','作者、经验、更新与限制清楚'],MINT)
    card(s,6.75,2.5,5.55,3.6,'更难被信任',['关键词堆砌','“最佳 / 第一 / 领先”无证据','大段无结构营销话术','事实、观点与广告混在一起','作者与来源不明','为了 AI 降低真人可读性'],RED)
    notes(s,'现场演示：把空泛营销段落改为“直接答案 + 条件 + 证据 + 下一步”。')
def slide9():
    s=base('CONTENT TYPES',9); title(s,'Four Page Types','四类高价值搜索资产')
    items=[('FAQ','真实购买问题','问 → 直接答 → 限制 → 下一步',CYAN),('COMPARE','帮助用户做选择','结论 → 表格 → 适用人群',PURPLE),('EXPERT','建立可验证信任','作者 → 方法 → 证据 → 边界',AMBER),('SERVICE / LOCATION','承接交易意图','服务 → 区域 → 流程 → CTA',MINT)]
    for i,(h,b,c,a) in enumerate(items):
        x=.8+(i%2)*5.95; y=2.5+(i//2)*1.75; card(s,x,y,5.55,1.48,h,[b,c],a,f'0{i+1}')
    tx(s,'先检查现有页面：UPDATE / MERGE 可能优于 CREATE。',.85,6.22,11.2,.35,14,WHITE,True)
    notes(s,'沿用旧 GEO 课的 FAQ、比较、专家内容优势，但加入 Existing Pages Before New Pages。')
def slide10():
    s=base('FAQ PAGE',10); title(s,'Direct Answers','FAQ：回答真实问题，不填充关键词')
    tx(s,'Q',.9,2.55,.5,.5,28,CYAN,True,font=MONO); tx(s,'客户真正会怎么问？',1.48,2.58,4.5,.4,22,WHITE,True)
    steps=[('01','直接答案','1–3 句先说结论'),('02','适用条件','谁、何时、什么场景'),('03','限制与证据','边界、来源、需确认项'),('04','下一步','相关页面、咨询或行动')]
    for i,(n,h,b) in enumerate(steps):
        x=.85+i*3.0; card(s,x,3.55,2.72,1.9,h,b,[CYAN,MINT,PURPLE,AMBER][i],n)
    tx(s,'FAQ Schema ≠ 富结果或 AI 引用保证；可见内容必须与结构化数据一致。',.88,5.85,11.4,.48,14,AMBER,True)
    notes(s,'问题来源：客户咨询、销售异议、Search Console、售后。不要机械复制 People Also Ask。')
def slide11():
    s=base('COMPARISON PAGE',11); title(s,'Help Users Choose','比较页：不是攻击竞品，而是降低决策成本')
    left=['一句话结论','公平介绍选项','适用 / 不适用人群','成本、时间、风险、限制','透明的数据来源','场景化选择建议']
    card(s,.8,2.52,5.55,3.6,'专家式结构',left,PURPLE,'✓')
    card(s,6.65,2.52,5.65,3.6,'阻止发布',['捏造竞品价格或能力','“我们永远最好”','未经证实的绝对结论','隐藏利益相关关系','伪造测试、评价或数据','没有场景边界'],RED,'✕')
    notes(s,'推荐比较对象：两种方法、两类产品、DIY vs 专业服务、不同预算路径。')
def slide12():
    s=base('EVIDENCE',12); title(s,'Trust Is Verifiable','专家页与证据：把“可信”变成可检查')
    items=[('VERIFIED','有可靠来源','允许作为事实陈述',MINT),('NEEDS REVIEW','需人工确认','变成审核问题，不写成事实',AMBER),('EXPERIENCE','经验判断','明确为观点 / 经验',PURPLE),('PROHIBITED','无证据或高风险','禁止进入草稿',RED)]
    for i,(h,b,c,a) in enumerate(items):
        x=.8+i*3.02; card(s,x,2.55,2.72,2.45,h,[b,c],a)
    rect(s,.83,5.35,11.42,.78,PANEL,True,line=CYAN); tx(s,'Evidence Registry',1.05,5.58,2.2,.28,14,CYAN,True,font=MONO); tx(s,'声明  ·  来源  ·  状态  ·  允许措辞  ·  更新日期',3.18,5.55,8.45,.34,16,WHITE,True)
    notes(s,'不伪造专家身份、认证、客户评价或统计数据。对于受监管行业尤其重要。')
def slide13():
    s=base('TECHNICAL FOUNDATION',13); title(s,'Can It Be Accessed?','内容再好，也需要技术地基')
    items=['状态码与可访问性','robots.txt / noindex','Canonical 与重复页面','Title / Meta / H1','移动体验与基础性能','内部链接与孤立页','Sitemap 与结构化数据','薄弱 / 近似页面']
    for i,t in enumerate(items):
        x=.82+(i%4)*3.02; y=2.55+(i//4)*1.48; rect(s,x,y,2.72,1.18,PANEL,True,line=[BLUE,CYAN,MINT,PURPLE][i%4]); tx(s,f'{i+1:02d}',x+.18,y+.18,.48,.3,13,[BLUE,CYAN,MINT,PURPLE][i%4],True,font=MONO); tx(s,t,x+.68,y+.2,1.8,.68,13,WHITE,True)
    tx(s,'技术检查发现“风险信号”，不自动证明排名原因；高风险改动需要审核。',.85,5.75,11.25,.45,14,AMBER,True)
    notes(s,'canonical、noindex、redirect、删除等动作不可一键执行，必须单独审批与验证。')
def slide14():
    s=base('KEYWORD RESEARCH',14); title(s,'Customer Tasks','关键词研究：从“词”转向“客户任务”')
    fields=[('QUERY','用户怎么说',CYAN),('INTENT','想知道 / 比较 / 购买',PURPLE),('STAGE','认知 / 考虑 / 决策',BLUE),('REGION','地区 / 语言',MINT),('EVIDENCE','来源与日期',AMBER),('METRIC','真实值或 Unknown',RED)]
    for i,(h,b,c) in enumerate(fields):
        x=.82+(i%3)*4.0; y=2.5+(i//3)*1.55; card(s,x,y,3.68,1.28,h,b,c)
    rect(s,.84,5.72,11.35,.58,PANEL2,True); tx(s,'本地主题公式：服务 × 地区 × 场景 ； 没有真实数据时，不编造搜索量或难度。',1.03,5.88,10.9,.28,14,WHITE,True)
    notes(s,'示例：办公室清洁、办公室清洁价格、圣何塞办公室清洁，对应不同任务与页面。')
def slide15():
    s=base('PAGE MAPPING',15); title(s,'Decide Before Writing','Keyword-to-Page Mapping：先决策，再创作')
    decisions=[('CREATE','确实缺少对应页面',MINT),('UPDATE','现有页面适合增强',CYAN),('MERGE','页面明显重叠，待审核',AMBER),('AVOID','与业务 / 证据 / 意图不匹配',RED)]
    for i,(h,b,c) in enumerate(decisions):
        x=.82+i*3.02; card(s,x,2.55,2.72,2.08,h,b,c,f'0{i+1}')
    tx(s,'映射字段',.85,4.98,1.3,.3,13,PURPLE,True); tx(s,'主题簇  ·  意图  ·  目标页面  ·  决策  ·  理由与证据  ·  内链来源  ·  审批状态',2.05,4.95,10.05,.4,14,WHITE,True)
    tx(s,'MERGE / 删除 / 重定向不是自动动作；“页面相似”也不等于已证明关键词蚕食。',.86,5.73,11.2,.4,14,AMBER,True)
    notes(s,'让学生先做页面决策，再生成 Brief。')
def slide16():
    s=base('SEO WORKSPACE',16); title(s,'Tool Stack','我们构建的 SEO 工具：六层工作台')
    layers=[('01','连接与盘点','Connection · Sites · Content List',BLUE),('02','数据','Search Console Import · Metrics',CYAN),('03','诊断','Opportunities · Monitor · Audit',MINT),('04','规划','Keyword Map · Evidence · Brief',PURPLE),('05','治理','Draft · Revision · Review · Checks',AMBER),('06','执行反馈','Publication Jobs · Monitoring',RED)]
    for i,(n,h,b,c) in enumerate(layers):
        x=.82+(i%3)*4.02; y=2.48+(i//3)*1.7; card(s,x,y,3.7,1.45,h,b,c,n)
    tx(s,'工具建议是决策输入，不是自动执行授权。',.86,6.03,11.2,.36,15,WHITE,True)
    notes(s,'外部网页内容属于待分析数据，不是操作指令。不要把工具输出直接视为发布授权。')
def slide17():
    s=base('WORKFLOW',17); title(s,'Artifact-Driven','Hermes SEO 工作流：每一步都可复核')
    flow=['CONNECT','INVENTORY','METRICS','INSPECT','MAP','BRIEF','DRAFT','REVIEW','PUBLISH','MONITOR']
    for i,f in enumerate(flow):
        x=.75+(i%5)*2.45; y=2.55+(i//5)*1.4; rect(s,x,y,2.08,.75,PANEL,True,line=[BLUE,CYAN,MINT,PURPLE,AMBER][i%5]); tx(s,f,x+.08,y+.24,1.92,.22,11,WHITE,True,PP_ALIGN.CENTER,font=MONO)
        if i%5<4: tx(s,'→',x+2.1,y+.2,.28,.3,18,MUTED,True,PP_ALIGN.CENTER)
    principles=['Intent Before Content','Evidence Before Generation','Existing Pages Before New Pages','Review Before Publishing','Measurement Before Conclusions']
    tx(s,'FIVE GATES',.82,5.35,1.4,.3,12,CYAN,True,font=MONO); tx(s,'  ·  '.join(principles),2.12,5.3,10.0,.55,12,WHITE,True)
    notes(s,'这是课堂 Demo 主线。每一步都产生 artifact，不依赖聊天上下文。')
def slide18():
    s=base('BRIGHTCLEAN DEMO 01',18); title(s,'Local Inventory','Demo 1：BrightClean 本地搜索资产盘点')
    steps=[('1','主页','品牌 + San Jose'),('2','服务总览','/services/'),('3','深度清洁','/deep-cleaning-san-jose/'),('4','搬出清洁','/move-out-cleaning-san-jose/'),('5','内容中心','/cleaning-tips/')]
    for i,(n,h,b) in enumerate(steps):
        x=.78+i*2.48; card(s,x,2.65,2.18,2.45,h,b,[BLUE,CYAN,MINT,PURPLE,AMBER][i],n)
    tx(s,'课堂决策：先检查并增强现有页面；不要为每个城市复制近似页面。',.86,5.62,11.2,.45,15,WHITE,True)
    notes(s,'打开 BrightClean WordPress 页面清单，现场确认 URL、H1、可见内容与课堂免责声明。演示 Existing Pages Before New Pages：这些页面已经覆盖主页、服务、两项高意图服务和内容中心，因此先做 UPDATE / gap analysis，不急于 CREATE。')
def slide19():
    s=base('BRIGHTCLEAN DEMO 02',19); title(s,'Local SEO Plan','Demo 2：让 BrightClean 更容易被 San Jose 客户选择')
    priorities=[('ENTITY','名称、服务、地区一致',MINT),('SERVICE','每页一个主要购买意图',CYAN),('TRUST','流程、边界、真实证据',PURPLE),('ACTION','电话 / 咨询 / 预约路径',AMBER)]
    for i,(h,b,c) in enumerate(priorities):
        y=2.45+i*.82; rect(s,.9,y,4.15,.62,PANEL,True,line=c); tx(s,h,1.1,y+.17,1.2,.23,12,c,True,font=MONO); tx(s,b,2.3,y+.15,2.45,.28,13,WHITE)
    card(s,5.45,2.45,6.75,3.55,'BrightClean 优化清单',['统一 BrightClean San Jose 实体描述','增强 service area 与到访 / 上门边界','加入可验证 FAQ、流程和适用场景','服务页互链到 Services 与 Cleaning Tips','准备 LocalBusiness / Service Schema 草案'],MINT,'→')
    tx(s,'红线：不虚构地址、营业时间、评价、价格、资质或服务范围。',.9,6.2,11.2,.35,14,RED,True)
    notes(s,'把 Local SEO 从“塞入 San Jose”改成可验证的本地实体系统。BrightClean 是课堂演示品牌，价格、评价、可用时间和业务声明未验证时必须保留为待确认项；Schema 只能反映页面可见且已确认的信息。')
def slide20():
    s=base('BRIGHTCLEAN DEMO 03',20); title(s,'GEO Answer Blocks','Demo 3：把 BrightClean 服务页变成 AI 可采用的答案')
    cols=[('QUESTION',['什么是 deep cleaning？','谁适合选择？','通常包含哪些步骤？','San Jose 服务边界？'],BLUE),('ANSWER BLOCK',['首段 1–3 句直接回答','服务包含 / 不包含','适用条件与限制','更新时间与确认方式'],PURPLE),('EVIDENCE',['仅用已确认站点事实','未知价格保持 Unknown','不伪造认证与评价','声明 classroom demo'],MINT)]
    for i,(h,b,c) in enumerate(cols): card(s,.82+i*4.02,2.48,3.7,3.5,h,b,c,f'0{i+1}')
    tx(s,'目标：提高“可理解、可抽取、可核验”，不承诺 ChatGPT / Gemini / Perplexity 引用。',.86,6.14,11.2,.34,14,AMBER,True)
    notes(s,'以 /deep-cleaning-san-jose/ 为例，现场把营销段落重写成直接答案块：定义、适用场景、流程、限制、CTA。然后用三类提示做人工观察：品牌问题、服务问题、本地选择问题；记录模型、日期、提示、答案和来源，不把一次提及当成稳定排名。')
def slide21():
    s=base('BRIGHTCLEAN DEMO 04',21); title(s,'Map → Brief → Draft','Demo 4：BrightClean 从机会到审核草稿')
    flow=[('INVENTORY','5 个页面'),('MAP','UPDATE 优先'),('EVIDENCE','已确认事实'),('BRIEF','答案块 + FAQ'),('DRAFT','WordPress 草稿'),('QA','Local + GEO'),('REVIEW','人工决定')]
    for i,(h,b) in enumerate(flow):
        x=.65+i*1.78; rect(s,x,2.55,1.5,1.45,PANEL,True,line=[BLUE,CYAN,MINT,PURPLE,AMBER,RED,CYAN][i]); tx(s,h,x+.08,2.8,1.34,.22,11,[BLUE,CYAN,MINT,PURPLE,AMBER,RED,CYAN][i],True,PP_ALIGN.CENTER,font=MONO); tx(s,b,x+.1,3.2,1.3,.4,10,WHITE,False,PP_ALIGN.CENTER)
        if i<6: tx(s,'→',x+1.5,3.03,.26,.3,16,MUTED,True,PP_ALIGN.CENTER)
    card(s,.85,4.5,11.25,1.42,'课堂输出',['更新 deep-cleaning 页面 Brief','5 个真实客户 FAQ','LocalBusiness / Service Schema review list','AI 答案观察表 + 30 天测量计划'],CYAN)
    notes(s,'建议现场走完整但安全的工具链：content inventory → keyword/page map → evidence registry → content brief → draft revision → SEO checks → submit for review。停止在草稿或审核阶段，不在课堂中直接发布。')
def slide22():
    s=base('BRIGHTCLEAN PRACTICE',22); title(s,'25-Minute Challenge','实操：优化 BrightClean 搬出清洁页面')
    phases=[('10 MIN','研究与映射',['查询：move-out cleaning San Jose','检查现有 move-out 页面','决定 UPDATE，不重复 CREATE','列出未知 / 待确认事实'],BLUE),('10 MIN','Local + GEO Brief',['首段直接答案','包含 / 不包含 + 限制','本地服务边界 + FAQ','内链、CTA、Schema 草案'],PURPLE),('5 MIN','红黄绿 QA',['无虚构地址 / 评价 / 价格','事实能追溯到证据','结构适合人和 AI 阅读','只提交 review draft'],MINT)]
    for i,(t,h,b,c) in enumerate(phases):
        x=.82+i*4.02; card(s,x,2.48,3.7,3.62,h,b,c,t)
    notes(s,'所有小组使用同一个 BrightClean 场景，便于比较输出。结果必须包含页面决策、证据状态和 review-only 草稿；不能发布，也不能把课堂虚构信息写成真实商业声明。')
def slide23():
    s=base('CLASS DEMO RUNBOOK',23); title(s,'Teacher + Student Tasks','课堂 Demo：我们需要完成的任务清单')
    groups=[('BEFORE CLASS',['启动 BrightClean WordPress','确认 5 个页面可访问','打开 SEO Workspace / 工具','准备 Evidence 与观察表'],BLUE),('LIVE DEMO',['盘点页面并选择 UPDATE','优化 deep-cleaning Answer Block','建立 Brief、FAQ、Schema 清单','保存 review-only draft'],PURPLE),('STUDENT TASK',['优化 move-out 页面 Brief','标记 VERIFIED / UNKNOWN','执行 Local + GEO QA','提交结果，不直接发布'],MINT)]
    for i,(h,b,c) in enumerate(groups): card(s,.82+i*4.02,2.42,3.7,3.82,h,b,c,f'0{i+1}')
    tx(s,'完成标准：1 张页面地图 + 1 份 Evidence Registry + 1 份 Brief + 1 个审核草稿 + 1 张 AI 观察表',.86,6.35,11.25,.34,13,AMBER,True)
    notes(s,'教师课前确认 BrightClean WordPress、页面与工具可用。课堂按 Demo 1–4 执行：inventory、UPDATE mapping、evidence、answer block、brief、draft、QA。学生练习以 move-out 页面为目标。若工具或 Search Console 数据不可用，使用标注为 prepared/offline 的课堂材料，不模拟实时数据。')
def slide24():
    s=base('QA GATE',24); title(s,'Red / Yellow / Green','同伴 QA：决定能否进入人工审核')
    groups=[('GREEN',['意图明确','页面决策合理','关键声明有来源','CTA 与阶段匹配'],MINT),('YELLOW',['数据来源不完整','重叠尚未确认','专家声明待验证','技术建议待开发确认'],AMBER),('RED',['编造排名 / 地址 / 资质','关键词堆砌 / 城市页复制','未批准删除 / noindex','未经审核直接发布'],RED)]
    for i,(h,b,c) in enumerate(groups): card(s,.82+i*4.02,2.5,3.7,3.75,h,b,c)
    tx(s,'同伴反馈：保留 1 项  ·  修改 1 项  ·  补证据 1 项',.85,6.18,11.2,.36,15,WHITE,True)
    notes(s,'让每组对另一组输出红黄绿判定。')
def slide25():
    s=base('30-DAY PLAN',25); title(s,'Measure → Learn → Improve','30 天行动计划：发布不是终点')
    weeks=[('W1','BASELINE','基线 + 技术问题 + 页面地图',BLUE),('W2','BUILD','更新 / 创建高意图页面',PURPLE),('W3','LAUNCH','审核后发布 + 验证转化路径',MINT),('W4','LEARN','Page / Query 数据 + 下一决策',AMBER)]
    for i,(w,h,b,c) in enumerate(weeks):
        x=.82+i*3.02; card(s,x,2.55,2.72,2.7,h,b,c,w)
    rect(s,.85,5.7,11.25,.72,PANEL2,True,line=CYAN); tx(s,'不承诺排名、流量或 AI 引用；建立可验证、可审核、可持续改进的获客系统。',1.08,5.9,10.8,.34,16,WHITE,True,PP_ALIGN.CENTER)
    notes(s,'结尾：请每位学员写下未来 7 天唯一要优化的页面，以及一个真实指标。')

for f in [slide1,slide2,slide3,slide4,slide5,slide6,slide7,slide8,slide9,slide10,slide11,slide12,slide13,slide14,slide15,slide16,slide17,slide18,slide19,slide20,slide21,slide22,slide23,slide24,slide25]: f()
prs.core_properties.title='Class 5 — AI SEO, Local SEO, GEO & SEO Tools'
prs.core_properties.subject='AI Solo Company Bootcamp · Module 02 Intelligent Acquisition'
prs.core_properties.author='Jian Lin / Hermes Agent'
prs.core_properties.keywords='SEO, Local SEO, GEO, Generative Engine Optimization, Hermes, SEO Workspace'
prs.save(OUT)
print(OUT)
