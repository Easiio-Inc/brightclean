#!/usr/bin/env python3
"""生成 Class 4 AI SEO 简体中文学生指南（BrightClean 课堂案例）。"""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"Class-4-AI-SEO-Concepts-and-BrightClean-Workflow-Chinese.docx"
NAVY,TEAL,PALE,LIGHT,ORANGE="173F5F","138A8A","EAF5F5","F4F7FA","E9783D"
DARK=RGBColor(23,63,95)
def shade(c,fill):
 p=c._tc.get_or_add_tcPr(); s=p.find(qn("w:shd")) or OxmlElement("w:shd");
 if s.getparent() is None:p.append(s)
 s.set(qn("w:fill"),fill)
def field(p,ins):
 f=OxmlElement("w:fldSimple");f.set(qn("w:instr"),ins);p._p.append(f)
def setup(d):
 for s in d.sections:
  s.top_margin=s.bottom_margin=Inches(.58);s.left_margin=s.right_margin=Inches(.68)
  h=s.header.paragraphs[0];h.text="AI SOLO COMPANY · CLASS 4 · AI SEO";h.alignment=WD_ALIGN_PARAGRAPH.RIGHT
  for r in h.runs:r.font.size=Pt(8);r.bold=True;r.font.color.rgb=DARK
  f=s.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=f.add_run("学生学习指南  •  ");r.font.size=Pt(8);r.font.color.rgb=RGBColor(95,105,115);field(f,"PAGE")
 for n in ["Normal","Title","Subtitle","Heading 1","Heading 2","Heading 3"]:
  st=d.styles[n];st.font.name="Microsoft YaHei";st._element.rPr.rFonts.set(qn("w:eastAsia"),"Microsoft YaHei")
 d.styles["Normal"].font.size=Pt(10.5);d.styles["Normal"].paragraph_format.space_after=Pt(5)
 d.styles["Title"].font.size=Pt(30);d.styles["Title"].font.bold=True;d.styles["Title"].font.color.rgb=DARK
 d.styles["Subtitle"].font.size=Pt(15);d.styles["Subtitle"].font.color.rgb=RGBColor(19,138,138)
 for n in (1,2,3):d.styles[f"Heading {n}"].font.color.rgb=DARK
def heading(d,x,l=1):d.add_heading(x,level=l)
def page(d):d.add_page_break()
def bullets(d,x,num=False):
 for v in x:d.add_paragraph(v,style="List Number" if num else "List Bullet")
def callout(d,label,text,fill=PALE):
 t=d.add_table(rows=1,cols=1);t.alignment=WD_TABLE_ALIGNMENT.CENTER;c=t.cell(0,0);shade(c,fill);p=c.paragraphs[0];r=p.add_run(label+"  ");r.bold=True;r.font.color.rgb=DARK;p.add_run(text);d.add_paragraph().paragraph_format.space_after=Pt(0)
def table(d,heads,rows):
 t=d.add_table(rows=1,cols=len(heads));t.style="Table Grid";t.alignment=WD_TABLE_ALIGNMENT.CENTER
 for i,x in enumerate(heads):c=t.rows[0].cells[i];shade(c,NAVY);r=c.paragraphs[0].add_run(x);r.bold=True;r.font.color.rgb=RGBColor(255,255,255)
 for j,row in enumerate(rows):
  cs=t.add_row().cells
  for i,x in enumerate(row):cs[i].text=str(x);cs[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER;shade(cs[i],LIGHT) if j%2 else None
 return t

d=Document();setup(d)
p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=p.add_run("CLASS 4 学生指南");r.bold=True;r.font.size=Pt(15);r.font.color.rgb=RGBColor(19,138,138)
p=d.add_paragraph(style="Title");p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.add_run("AI SEO 核心概念\n与 BrightClean 工作流")
p=d.add_paragraph("AI 如何支持调研、页面规划、基于证据的写作、质量审核、WordPress 草稿与效果衡量",style="Subtitle");p.alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_paragraph("BrightClean San Jose · 虚构课堂企业",style="Subtitle").alignment=WD_ALIGN_PARAGRAPH.CENTER
callout(d,"课堂三原则","先判断意图，再创作内容  •  先核验证据，再生成文本  •  先人工审核，再发布","DCEEEF")
d.add_paragraph("本指南用实用语言讲解现代搜索引擎优化（Search Engine Optimization，SEO）。AI 是受控助手，不是自动化内容工厂。所有 BrightClean 商业示例均为虚构课堂数据，不得当作已核实的现实信息。")

page(d);heading(d,"1. 学习目标")
d.add_paragraph("完成 Class 4 后，你应能解释 SEO、识别搜索意图、决定新建还是更新页面、制作基于证据的内容简报、安全使用 AI 起草、完成 SEO 质量保证（Quality Assurance，QA），并准备供人工审核的 WordPress 草稿。")
heading(d,"你将完成的成果",2);bullets(d,["说明受众、服务、地区和转化目标的业务简报。","把事实分成已核实、待核实和禁止使用的证据登记表。","标明来源的关键词调研表和关键词—页面映射。","内容简报与一份基于证据的页面草稿。","带 PASS（通过）、NEEDS REVIEW（需要审核）或 BLOCK（阻止）状态的 SEO QA 报告。","WordPress Draft（草稿）或草稿截图——绝不自动发布。","使用 Search Console 和一个转化信号的两周衡量计划。"])
heading(d,"AI 能做什么、不能独自决定什么",2);table(d,["AI 可以协助","AI 不得独自决定"],[("整理关键词与问题","商业声明是否真实"),("判断可能的意图","新页面是否应发布"),("建议大纲和元数据","SEO 数据是否证明因果关系"),("依据已批准证据起草","咨询是否等于确认预订"),("执行可重复的 QA","内容是否可跳过审核上线")])

page(d);heading(d,"2. 什么是 SEO？")
d.add_paragraph("SEO 是让网站易于理解、访问、有用且相关的实践，使搜索引擎能发现页面，也让用户选择合适结果。它把真实需求连接到网站上最有帮助的页面。")
callout(d,"简单模型","用户有任务 → 输入搜索词 → 评估结果 → 访问页面 → 完成有价值的行动。")
heading(d,"SEO 是系统，不是单一技巧",2);table(d,["领域","目的","BrightClean 示例"],[("技术 SEO（Technical SEO）","帮助抓取工具访问并理解网站","可索引页面、有效链接、移动端布局、站点地图"),("页面 SEO（On-page SEO）","让单页清晰且相关","标题、H1、层级、服务信息、CTA"),("内容策略","覆盖有用任务而不重复","仅在意图不同的情况下拆分服务页"),("本地 SEO（Local SEO）","连接企业与地理需求","San Jose 场景与已核实服务范围"),("权威与信任","用可靠证据支持声明","批准来源中的政策和业务事实"),("衡量","确定改进方向","查询、展示、点击、CTR、转化")])
callout(d,"重要边界","SEO 不保证排名、流量、潜在客户或收入。搜索结果和竞争环境会变化，衡量也有局限。","FCE9DF")

page(d);heading(d,"3. 搜索意图：理解用户任务")
d.add_paragraph("搜索意图（Search Intent）是搜索者想完成的任务。同一主题因意图不同，可能需要不同页面。")
table(d,["意图","用户目标","典型页面","查询示例"],[("信息型","学习或解决问题","指南、文章、FAQ","how to prepare for move-out cleaning"),("导航型","到达已知品牌或页面","首页或品牌页","BrightClean San Jose"),("商业调查型","行动前比较选项","服务/比较页","best move-out cleaning san jose"),("交易型","询价、购买、预约或联系","服务/落地页","move out cleaning san jose quote")])
heading(d,"意图与页面匹配",2);bullets(d,["不要用泛泛的博客文章回答服务选购查询。","不要为每个关键词都强行新建页面。","有实时证据时检查当前搜索结果；绝不虚构搜索结果页（SERP）分析。","查询可能包含混合意图；记录不确定性，不要假装结论绝对精确。"])
callout(d,"课堂示例","“move out cleaning san jose” 先作为本地商业/交易意图假设；仍须核对现有网站，并在可用时检查当前搜索结果证据。")

page(d);heading(d,"4. 关键词、主题、实体与聚类")
heading(d,"关键词（Keyword）",2);d.add_paragraph("关键词代表搜索需求的词或短语，用来理解语言和意图，不是需要机械重复的密度指标。")
heading(d,"主题与实体（Entity）",2);d.add_paragraph("主题是页面覆盖的较大议题；实体是帮助明确含义的特定人物、地点、组织、服务或概念，如 San Jose、move-out cleaning、apartment、landlord、checklist 或 service policy。")
heading(d,"关键词聚类（Keyword Cluster）",2);d.add_paragraph("聚类把可由同一页面充分回答的查询放在一起，避免重复页，并鼓励制作一个扎实资源而非多个单薄页面。")
table(d,["候选查询","可能聚类","可能页面"],[("move out cleaning san jose","本地搬出清洁服务","Move-Out Cleaning in San Jose"),("end of lease cleaning san jose","本地搬出清洁服务","意图和服务一致时使用同一页"),("move out cleaning checklist","准备信息","视深度使用指南或页面章节"),("deep cleaning san jose","本地深度清洁","现有深度清洁页")])
callout(d,"禁止虚假指标","若搜索量、难度或 CPC 没有已连接的数据提供方，请留空或标注“未经核实的课堂假设”。","FCE9DF")

page(d);heading(d,"5. 新建页面前先查现有页面")
d.add_paragraph("生成内容前，把关键词聚类与真实网站页面清单比较，并从四种动作中选择：")
table(d,["决策","含义","示例"],[("CREATE（新建）","没有合适页面且该意图值得独立页面","批准后创建服务页草稿"),("UPDATE（更新）","已有合适页面但需要改进","改进现有搬出清洁页"),("MERGE（合并）","多个页面竞争或重复同一任务","制定经审核的合并计划；不得自动删除"),("AVOID（避免）","会重复、缺证据或价值很低","停止生成并记录原因")])
heading(d,"关键词蚕食：谨慎表述",2);d.add_paragraph("关键词蚕食（Keyword Cannibalization）指多个页面可能争夺同一搜索意图。词语相似本身不能证明问题；建议合并前要检查页面目的、查询数据、内部链接与搜索表现。")
callout(d,"审批关卡","起草前必须获得 CREATE（新建）、UPDATE（更新）或 MERGE（合并）的批准；AVOID（避免）会停止内容生成。")

page(d);heading(d,"6. 生成前先核验证据")
d.add_paragraph("证据登记表记录哪些商业事实可以使用，防止 AI 编造看似吸引人却无依据的细节。")
table(d,["声明","状态","使用方法"],[("BrightClean serves San Jose","仅在批准来源支持时为 VERIFIED（已核实）","可引用来源使用"),("具体价格或最低消费","除非批准，否则 NEEDS VERIFICATION（待核实）","暂不发布"),("Guaranteed same-day availability","PROHIBITED（禁止）/无依据","省略；生成时应阻止"),("客户评价或奖项","NEEDS VERIFICATION（待核实）","需要真实来源与许可"),("咨询等于确认预订","PROHIBITED（禁止）","只能说已提交请求")])
heading(d,"实用字段",2);bullets(d,["声明 ID 与准确措辞","状态：VERIFIED（已核实）、NEEDS VERIFICATION（待核实）或 PROHIBITED（禁止）","来源名称或 URL","检查日期与负责人","允许的措辞及限制","允许使用该声明的页面"])
callout(d,"规则","流畅的 AI 句子不是证据。缺少来源，就仍然缺少依据。","FCE9DF")

page(d);heading(d,"7. 内容简报：先规划，再起草")
d.add_paragraph("内容简报（Content Brief）是单个页面经批准的计划，让人类或 AI 写作者始终与意图、证据、页面类型及业务目标一致。")
table(d,["简报字段","BrightClean 课堂示例"],[("主要任务","帮助 San Jose 居民评估搬出清洁"),("页面类型","本地服务页"),("目标聚类","move-out / end-of-lease cleaning in San Jose"),("受众","准备搬家的租客、房主或物业经理"),("大纲","适用场景；范围；准备；流程；政策；FAQ；CTA"),("必要证据","已核实的服务范围、地区、联系方式与政策"),("内部链接","服务、深度清洁、清洁提示、联系/咨询"),("CTA","请求信息或估价；不得暗示已预订"),("禁止声明","未核实价格、保证、奖项、评价、可用时间")])
heading(d,"基本页面元素",2);bullets(d,["清晰的标题标签和一个描述性 H1","直接回答任务的有用开头","逻辑清楚的 H2/H3 与易扫读段落","自然语言、实体、问题和相关子主题","描述性内部链接","经人工批准的图片文件名、替代文本和适当说明","真实的 CTA 与可审核元数据"])

page(d);heading(d,"8. 用 AI 制作基于证据的草稿")
d.add_paragraph("AI 写作者只接收已批准的页面映射决策、内容简报和证据登记表。先生成小样，而不是大批量内容。")
heading(d,"推荐提示词结构",2);callout(d,"提示词模板","角色 + 受众任务 + 已批准页面类型 + 大纲 + 已核实证据 + 禁止声明 + 内部链接 + CTA 边界 + 输出格式。",LIGHT)
heading(d,"起草控制",2);bullets(d,["只使用已批准的商业事实。","保留不确定性和限制。","不得编造统计、推荐语、资质、价格或可用时间。","不得把目标短语塞进每个标题。","为完成任务的人写作，而不是为搜索引擎分数写作。","生成内容始终保持工作稿或草稿状态。"])
table(d,["不好的 AI SEO","更好的 AI SEO"],[("“BrightClean is San Jose’s #1 cleaner.”","只描述已核实的服务与政策。"),("每句都重复关键词。","使用自然表达和相关概念。"),("自动创建 50 个页面。","新建或更新一个已批准页面，再衡量。"),("生成结束就发布。","先 QA，再交人工审核草稿。")])

page(d);heading(d,"9. 负责任的 AI 视觉与图片 SEO")
d.add_paragraph("相关、优化且无障碍的图片能提升实用性。AI 视觉可建议元数据，但观察结果与措辞必须由人批准。")
table(d,["元素","目的","示例"],[("文件名","有意义地识别素材","move-out-cleaning-empty-living-room.jpg"),("替代文本（Alt Text）","为无障碍描述功能/内容","Empty living room prepared for move-out cleaning"),("图片说明","补充可见上下文","A cleared living room before a move-out cleaning visit"),("压缩/尺寸","改善页面性能","使用尺寸合适的 WebP/JPEG")])
bullets(d,["不得从外观推断霉菌、危险、健康状况、费用、时长或受保护属性。","课堂练习不得上传人脸、地址、文件或敏感图片。","装饰图可使用空替代文本；不要为填字段而塞关键词。","替代文本应描述图片，而不是为企业做广告。"])

page(d);heading(d,"10. SEO QA：质量关卡")
d.add_paragraph("QA 对照已批准输入检查草稿；它不能证明 Google 一定会收录页面或给予排名。")
table(d,["QA 领域","检查问题"],[("意图","页面是否完成用户任务？"),("证据","每项商业声明能否追溯到批准来源？"),("页面映射","是否与现有页面重复或冲突？"),("结构","标题、H1、层级、链接和 CTA 是否清楚？"),("质量","内容是否有用、原创、自然且具体？"),("图片","文件名、替代文本、说明、隐私和尺寸是否合适？"),("技术","可索引性、canonical、状态、移动端和性能问题是否已知？"),("发布","结果是否仍是等待审核的草稿？")])
table(d,["状态","含义","下一步"],[("PASS（通过）","符合批准的简报和证据控制","准备审核草稿——不是发布"),("NEEDS REVIEW（需要审核）","仍需人工决定或缺少事实","返回相应产物"),("BLOCK（阻止）","无依据声明、不安全动作或重大不匹配","停止交接并修正上游输入")])
callout(d,"BLOCK（阻止）示例","草稿称 guaranteed same-day service，但证据登记表不支持。继续前须删除声明或取得批准证据。","FCE9DF")

page(d);heading(d,"11. WordPress 草稿交接")
d.add_paragraph("CMS 交接与内容生成分开。学生必须明确草稿放在哪里、将改变什么。")
heading(d,"审核包",2);bullets(d,["目标 WordPress 站点及页面/文章类型","CREATE（新建）或 UPDATE（更新）决策与目标 URL","标题、slug、正文、摘要、特色图片和受支持 SEO 字段","渲染预览；更新时还需清晰差异对比","QA 报告与未解决限制","状态必须设为 Draft（草稿）或 Pending Review（等待审核）"])
callout(d,"发布边界","QA PASS（通过）仅表示“可交人工审核”，绝不表示“获准发布”。发布必须是另一个明确、独立的人工动作。")
heading(d,"BrightClean 课堂流程",2);bullets(d,["打开 WordPress 管理后台，确认正确的 BrightClean 目标。","再次检查现有页面清单。","只新建或更新已批准的草稿。","检查格式、链接、图片、元数据和移动端呈现。","保存 Draft ID 或截图作为作业凭证。"],True)

page(d);heading(d,"12. 衡量、学习与改进")
d.add_paragraph("SEO 在发布后仍会继续。衡量帮助选择更新、调查或监控动作，但不会自动证明指标变化的原因。")
table(d,["指标","告诉我们什么","注意"],[("展示次数（Impressions）","页面/查询出现频率","没有展示不一定等于零需求"),("点击（Clicks）","来自搜索结果的访问","受排名、标题、SERP 特性与意图影响"),("CTR（点击率）","点击数除以展示数","比较相似查询/页面场景"),("平均排名","大致可见度","因查询、地点、设备和时间而变"),("转化（Conversions）","咨询等有价值行动","归因可能不完整或涉及多触点")])
heading(d,"两周计划示例",2);bullets(d,["GSC：分别监测页面展示、查询点击与 CTR。","GA4/CRM：监测一个定义明确的咨询转化，不暴露个人数据。","记录日期、页面版本、来源与限制。","选择 UPDATE（更新）、INVESTIGATE（调查）或 MONITOR（监控）；不要用稀疏数据强行下结论。"])
callout(d,"良好解读","“本期 CTR 下降”是观察；“新标题导致下降”是需要更强证据的因果声明。")

page(d);heading(d,"13. Class 4 AI SEO 端到端工作流")
table(d,["阶段","学生问题","产物 / 关卡"],[("1. 业务输入","谁、什么、哪里、什么有价值行动？","business_brief.json"),("2. 证据","哪些声明已批准？","evidence_registry.json"),("3. 调研","用户使用哪些任务与语言？","keyword_research.xlsx"),("4. 意图","哪种页面最能完成任务？","意图假设 / SERP 证据"),("5. 映射","合适页面是否已存在？","CREATE / UPDATE / MERGE / AVOID 批准"),("6. 简报","页面究竟要做什么？","content_brief.json"),("7. 起草","AI 能否只依据批准输入写作？","article_draft.md"),("8. QA","是否有用、准确、安全且不重复？","PASS / NEEDS REVIEW / BLOCK"),("9. WordPress","人工在哪里审核？","Draft ID 或截图"),("10. 衡量","观察什么、何时观察？","measurement_plan.json")])
callout(d,"工作流记忆法","业务事实 → 证据 → 关键词 → 意图 → 页面映射 → 简报 → 基于证据的草稿 → QA → WordPress Draft（草稿）→ 衡量","DCEEEF")

page(d);heading(d,"14. BrightClean 完整示例")
callout(d,"起始查询","move out cleaning san jose",LIGHT);bullets(d,["意图假设：本地商业/交易型。","清单结果：现有 /move-out-cleaning-san-jose/ 课堂页面。","可能决策：UPDATE（更新）而不是 CREATE（新建），但须教师批准。","证据需求：已核实的服务范围、服务地区、政策、联系方式，以及允许使用的价格措辞。","简报目标：帮助用户理解服务、准备访问并提交咨询。","草稿边界：不编造价格、可用时间、评价、保证、资质或预订确认。","QA：检查意图、事实、重叠、标题、链接、图片元数据、CTA 与草稿状态。","交接：更新 WordPress Draft（草稿），审核完成前保留原版本。"])
heading(d,"示例大纲",2);bullets(d,["H1: Move-Out Cleaning in San Jose","When move-out cleaning may be useful","What the service may include (verified scope only)","How to prepare before the visit","Service-area and policy information","Frequently asked questions","CTA: Request information or an estimate"])
heading(d,"建议内部链接",2);bullets(d,["General services page","Deep-cleaning service page","Cleaning tips","Inquiry/contact path"])

page(d);heading(d,"15. 学生工作坊")
heading(d,"A 部分——判断意图",2);d.add_paragraph("对每个查询写出可能意图、漏斗阶段、页面类型和不确定性：")
table(d,["查询","意图","页面类型","备注"],[("how to prepare for move out cleaning","","",""),("deep cleaning san jose","","",""),("BrightClean phone number","","",""),("move out cleaning quote san jose","","","")])
heading(d,"B 部分——页面映射决策",2);d.add_paragraph("使用 BrightClean 页面清单选择 CREATE（新建）、UPDATE（更新）、MERGE（合并）或 AVOID（避免）。记录证据并在起草前申请批准。")
heading(d,"C 部分——建立证据登记表",2);d.add_paragraph("至少分类 8 项声明，其中至少 2 项 NEEDS VERIFICATION（待核实）、1 项 PROHIBITED（禁止）。")
heading(d,"D 部分——起草与 QA",2);bullets(d,["创建一份已批准的内容简报。","依据简报和证据登记表生成短样稿。","植入或识别一项无依据声明，并展示 QA 如何将其 BLOCK（阻止）。","修改草稿，重新运行 QA，并准备 WordPress Draft（草稿）交接。"],True)

page(d);heading(d,"16. 常见错误与修正")
table(d,["错误","失败原因","修正"],[("从“写一篇文章”开始","意图和页面匹配未知","先调研并映射"),("编造搜索量/难度","虚假精确","注明来源或留空"),("每个关键词建一页","内容单薄且重复","按共同意图聚类"),("把重叠直接称为蚕食","证据不足","检查目的与表现"),("把 AI 文本当来源","流畅不等于核实","使用证据登记表"),("优化关键词密度","导致表达不自然","优先完成任务与清晰度"),("自动发布","跳过事实和业务审核","Draft → QA → 人工批准"),("声称 SEO 保证结果","排名不可控","说明目标、证据与限制")])

page(d);heading(d,"17. 知识检查")
qs=["为什么写作前要识别搜索意图？","关键词和关键词聚类有什么区别？","何时 UPDATE（更新）优于 CREATE（新建）？","为什么措辞相似不足以证明关键词蚕食？","证据登记表应包含什么？","QA PASS（通过）允许什么，又不允许什么？","为什么无依据的关键词指标应留空或标为假设？","从 SEO 衡量中各举一个观察和一个不合理的因果结论。"]
bullets(d,qs,True);heading(d,"简答参考",2);bullets(d,["意图决定正确页面类型和必须完成的任务。","关键词是查询短语；聚类是一页可满足的一组查询。","当合适页面已存在时应 UPDATE（更新）。","需页面目的和表现证据，不能只看词语重叠。","声明、状态、来源、允许措辞、日期、负责人和限制。","PASS（通过）允许交接审核草稿，不授权发布。","未标注的估计会制造虚假证据并误导决策。","观察：点击变化；无依据因果：某次编辑肯定导致变化。"])

page(d);heading(d,"18. 术语表")
table(d,["术语","学生友好定义"],[("Canonical URL（规范网址）","高度相似内容中优先使用的网址。"),("Conversion（转化）","合格咨询等有价值行动。"),("Crawl / Index（抓取/索引）","发现内容 / 存储并具备被检索资格。"),("CTR（点击率）","点击数除以展示数。"),("Entity（实体）","特定人物、地点、组织、服务或概念。"),("Evidence registry（证据登记表）","受控的声明、来源、状态和允许措辞清单。"),("H1","描述页面的主要可见标题。"),("Internal link（内部链接）","同一网站页面之间的链接。"),("Keyword cluster（关键词聚类）","因意图相同而可由一页满足的查询。"),("Metadata（元数据）","标题、描述等用于说明页面的信息。"),("Search intent（搜索意图）","搜索者要完成的任务。"),("SERP","搜索引擎结果页。"),("Sitemap（站点地图）","帮助发现网站 URL 的机器可读清单。"),("Slug","标识页面的 URL 路径段。"),("Structured data（结构化数据）","描述内容的机器可读标记；不保证排名。")])

page(d);heading(d,"19. 最终提交检查清单")
bullets(d,["已定义业务、受众、地区和转化目标。","关键词与 SERP 证据注明来源和限制。","建议 CREATE（新建）前已检查真实页面清单。","CREATE / UPDATE / MERGE / AVOID 已获明确批准。","商业声明可追溯到证据登记表。","简报与意图及批准页面类型一致。","草稿没有编造价格、评价、资质、可用时间或保证。","内部链接与图片元数据有用且经人工审核。","SEO QA 给出有解释的状态。","WordPress 内容保持 Draft（草稿）或 Pending Review（等待审核）。","衡量计划区分观察与因果结论。","未提交 API 密钥、私密分析 ID、个人 CRM 数据或敏感图片。"])
callout(d,"请记住","优秀的 AI SEO 是基于证据的受控决策，不是更快的大规模发布。详细的生成式引擎优化（Generative Engine Optimization，GEO）不在本课范围内。","DCEEEF")
d.core_properties.title="Class 4 AI SEO 核心概念与 BrightClean 工作流（简体中文）";d.core_properties.subject="基于证据的 AI SEO 学生指南";d.core_properties.author="AI Solo Company"
d.save(OUT);print(OUT)
