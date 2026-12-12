from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path

OUT = Path(__file__).with_name('AI-SEO-GEO-Skills-Student-Guide.docx')
BLUE = '173F5F'; TEAL = '00A6A6'; GOLD = 'F4B942'; PALE = 'EAF6F6'; DARK = '263238'; GRAY = '64748B'; RED = 'B42318'; WHITE='FFFFFF'

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = tcPr.find(qn('w:shd'))
    if shd is None: shd = OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'), fill)

def margins(cell, top=90, start=110, bottom=90, end=110):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None: tcMar=OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        el=tcMar.find(qn('w:'+m))
        if el is None: el=OxmlElement('w:'+m); tcMar.append(el)
        el.set(qn('w:w'),str(v)); el.set(qn('w:type'),'dxa')

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)

def add_run(p,text,bold=False,color=DARK,size=None,italic=False,font='Aptos'):
    r=p.add_run(text); r.bold=bold; r.italic=italic; r.font.name=font; r.font.color.rgb=RGBColor.from_string(color)
    if size: r.font.size=Pt(size)
    return r

def add_callout(doc,title,text,color=TEAL):
    t=doc.add_table(rows=1,cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False; t.columns[0].width=Inches(6.6)
    c=t.cell(0,0); shade(c,PALE); margins(c,140,160,140,160)
    p=c.paragraphs[0]; add_run(p,title.upper()+'  ',True,color,10); add_run(p,text,False,DARK,10)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)

def add_skill(doc,num,name,label,function,use,prompt,output):
    p=doc.add_paragraph(); p.style='Skill Heading'; add_run(p,f'{num:02d}  {name}',True,BLUE,14)
    badge=doc.add_paragraph(); badge.paragraph_format.space_after=Pt(4); add_run(badge,label.upper(),True,TEAL,8)
    for title,text in [('Function',function),('How to use',use),('Expected output',output)]:
        p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(3); add_run(p,title+': ',True,DARK,9.5); add_run(p,text,False,DARK,9.5)
    t=doc.add_table(rows=1,cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; c=t.cell(0,0); shade(c,'F4F7FA'); margins(c)
    p=c.paragraphs[0]; add_run(p,'TRY THIS PROMPT\n',True,TEAL,8); add_run(p,prompt,False,DARK,9,italic=True)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)

skills = [
('ai-seo-orchestrator','SEO · Workflow','Routes an end-to-end SEO request through the correct research, strategy, drafting, QA, and measurement skills.','Use first when you are unsure which SEO skill should run next, or when you need a complete controlled workflow. State the website, outcome, region, and whether you want an audit, plan, draft, or improvement cycle.','“Use the AI SEO orchestrator for BrightClean. Goal: improve the move-out cleaning page for San Jose. Select the smallest safe route and show every approval gate.”','A status board, selected route, required artifacts, blockers, and the next safe action.'),
('ai-seo-technical-site-audit','SEO · Discovery','Performs a bounded, read-only audit of crawlability, robots, sitemap, status codes, canonicals, duplication, broken links, and coverage limits.','Provide the live site URL or local site folder. Define a crawl boundary. Use before content planning so technical problems are not hidden by new copy.','“Audit https://example.com as a small business site. Stay read-only, inspect up to 30 pages, and prioritize findings by impact and confidence.”','A technical audit, page inventory, evidence, limitations, and prioritized fixes.'),
('ai-seo-page-inspector','SEO · Discovery','Inspects one page for observable on-page SEO, intent fit, content quality, schema, links, images, and review risks.','Provide one exact URL or local HTML file plus the intended keyword or customer task. Use when one page needs diagnosis rather than a whole-site crawl.','“Inspect this service page for the intent ‘move-out cleaning San Jose.’ Report facts only and do not edit the page.”','Markdown and normalized findings covering metadata, headings, content, links, images, schema, and risks.'),
('ai-seo-keyword-research-workbench','SEO · Research','Turns a business brief and seed topic into source-labeled keyword clusters, intents, questions, entities, and page-type ideas without fabricating metrics.','Provide business, offer, audience, region, topic, seed terms, and known data sources. If no live keyword provider is connected, treat volume and difficulty as unknown.','“Build keyword clusters for BrightClean move-out cleaning in San Jose. Label hypotheses and leave unavailable metrics blank.”','Keyword clusters with intent, funnel stage, region, questions, entities, source, and confidence.'),
('ai-seo-serp-intent-analyzer','SEO · Research','Uses retrieved current search-result evidence to identify dominant intent, page formats, visible features, ambiguity, and content implications.','Provide the exact query, target region, and language. Use only when live result retrieval is available; never represent a simulated SERP as current evidence.','“Analyze current results for ‘move out cleaning san jose’ in English for San Jose. Separate observed evidence from interpretation.”','Intent classification, observed result patterns, ambiguity, content implications, and limitations.'),
('ai-seo-keyword-page-mapper','SEO · Strategy','Compares keyword clusters with a real page inventory and recommends CREATE, UPDATE, MERGE, or AVOID before drafting.','Supply approved keyword research and the actual website inventory. Review the recommendation; structural changes require human approval.','“Map these keyword clusters to BrightClean’s existing pages. Recommend CREATE, UPDATE, MERGE, or AVOID and explain each decision.”','A keyword-to-page map, overlap warnings, rationale, and approval requests.'),
('ai-seo-evidence-registry','SEO/GEO · Evidence','Creates a claim-level registry of verified, unverified, and prohibited business facts so content and AI answers do not invent claims.','Provide visible website facts, approved business records, and source links. Classify prices, locations, services, policies, credentials, reviews, and availability before writing.','“Build an evidence registry for BrightClean. Mark each claim Verified, Needs Verification, or Prohibited, and retain its source.”','A reusable claims table with wording, status, source, restrictions, and permitted uses.'),
('ai-seo-internal-link-planner','SEO · Strategy','Builds a review-only internal-link plan from verified pages and content context without inventing URLs or forcing exact-match anchors.','Provide the page inventory, keyword-page map, and target page. Review every source URL, destination URL, anchor idea, and placement before editing.','“Plan internal links for the move-out cleaning page using only this verified inventory. Avoid repetitive exact-match anchors.”','A source-to-destination link plan with anchor options, placement rationale, and validation flags.'),
('ai-seo-content-brief-builder','SEO · Production','Converts an approved page-map decision and evidence registry into a grounded, writing-ready brief without writing the full article.','Use only after CREATE or UPDATE is approved. Provide the target keyword cluster, intent, page decision, evidence registry, and internal-link plan.','“Create a content brief for the approved UPDATE decision. Include outline, questions, evidence, links, CTA, and prohibited claims.”','Title/slug guidance, audience task, outline, evidence assignments, FAQs, links, CTA, and restrictions.'),
('website-seo-content','SEO · Production','Writes or improves page copy, titles, descriptions, headings, FAQs, schema suggestions, CTAs, links, and multilingual variants.','Give it an approved brief and evidence registry. Ask for a review draft—not publication—and specify the desired page type and tone.','“Write a review-only service-page draft from this approved brief. Use only verified claims and flag any missing information.”','Reviewable page copy and SEO fields aligned to the approved brief.'),
('ai-seo-image-optimizer','SEO · Production','Reviews an image in page context and recommends a privacy-safe filename, alt text, caption, placement, format, and performance treatment.','Provide the image and the page context. Describe only what is visibly supportable; alt text should serve accessibility, not keyword stuffing.','“Optimize this cleaning image for the approved service page. Do not infer people, hazards, results, or locations that are not visible.”','Filename, alt text, caption, placement, format/compression, and risk notes.'),
('ai-seo-qa-gate','SEO · Quality gate','Checks a draft against the approved brief, page decision, evidence registry, and publication controls; returns PASS, NEEDS_REVIEW, or BLOCK.','Run after drafting and before WordPress handoff. Fix upstream evidence or strategy problems rather than silently rewriting around them.','“Run the SEO QA gate on this draft using the attached brief, map, and evidence registry. Return traceable findings.”','A verdict, finding severity, evidence references, required corrections, and allowed next step.'),
('seo-workspace-blog-draft','SEO · CMS handoff','Creates a source-grounded, review-only WordPress draft with metadata, compatible HTML, version-safe saves, and SEO checks.','Use only after QA and destination confirmation. Always keep draft creation separate from publication and verify the saved revision.','“Create a review-only WordPress draft from this QA-passed article. Show the destination, revision, SEO fields, and verification result.”','A saved draft/revision and verification record; never automatic publication.'),
('ai-seo-search-performance-analyzer','SEO · Measurement','Analyzes real Search Console page and query datasets separately to find CTR anomalies, position bands, declines, and possible intent/overlap issues.','Provide verified date ranges and exported or connected Search Console data. Preserve nulls and dimensions; do not turn missing rows into zero.','“Analyze these Search Console page and query reports. Identify UPDATE, INVESTIGATE, or MONITOR opportunities without claiming causation.”','Evidence-backed opportunities, anomalies, limitations, and recommended next analysis.'),
('ai-seo-conversion-feedback-analyzer','SEO · Measurement','Combines landing-page, analytics, and CRM funnel evidence to identify SEO and CTA improvements while respecting attribution limits.','Provide aligned dates, landing pages, traffic data, and clearly defined funnel stages. Keep visits, inquiries, leads, quotes, bookings, and sales distinct.','“Compare verified landing-page traffic with CRM outcomes. Suggest reviewable improvements and state attribution limits.”','A funnel snapshot, observed gaps, hypotheses, and reviewable SEO/CTA recommendations.'),
('brightclean-local-seo-geo-demo','GEO · Local visibility','Runs the BrightClean Class 5 Local SEO + GEO learning workflow: identity, local intent, service-area coverage, answer readiness, FAQs, GBP drafts, citations/schema, and scorecards.','Use for the classroom demo or a BrightClean local-visibility exercise. Begin with the identity audit, demonstrate both answerable and unanswerable questions, and keep all external listing work preview-only.','“Run the BrightClean Local SEO & GEO workflow. Start with identity evidence, then test ‘Where does BrightClean operate?’ and one unsupported pricing question.”','Evidence cards, local intent map, grounded answers, missing facts, FAQ/schema previews, GBP package, and readiness indicators.'),
('seo-geo-growth','GEO · Campaign planning','Creates an integrated SEO and AI answer-engine plan with keyword clusters, intent pages, briefs, schema, internal links, and GEO tasks.','Provide a campaign brief, audience, locations, offer, verified claims, and channels. Use for planning; route detailed execution through the specialist skills.','“Create an SEO + GEO growth plan for a San Jose cleaning service using only the supplied business facts. Separate tasks, evidence needs, and approvals.”','A campaign-ready roadmap combining search pages, answer-engine tasks, schema, linking, and review gates.'),
('local-service-seo-gbp-launch','GEO · Launch','Turns a local-service offer into a practical local SEO, GEO, and Google Business Profile launch plan.','Provide a verified offer, category, service area, contact model, proof points, and existing pages/listings. Treat GBP actions as drafts unless an approved integration exists.','“Prepare a local SEO, GEO, and GBP launch plan for this verified service offer. Do not create unsupported city pages or claim the listing was updated.”','A launch checklist, page/content actions, GBP draft assets, local proof gaps, and measurement plan.'),
('keyword-research-skill','Student · Practice','A simplified, student-editable keyword exercise that expands seed terms, selects a primary keyword, explains intent, and proposes one content angle.','Use as the beginner entry point. Fill in business, offer, audience, region, topic, and seed keywords; then review the proposed primary term and next step.','“Use the student keyword research skill for a local cleaning company in San Jose. Show one primary keyword and five supporting keywords.”','A compact classroom keyword research brief and practical next action.'),
('seo-keyword-content-excel','Supporting · Workbook','Creates review-ready Excel workbooks from keyword or question lists, including topic design and controlled one-topic-per-request generation.','Use after keyword research and page mapping—not as a replacement for them. Supply approved keyword rows and required workbook columns.','“Build a review-ready content workbook from these approved keywords. Keep each topic independent and include status and evidence columns.”','An editable workbook for topic planning, content production, and review tracking.'),
('brightclean-wordpress-ai-seo-classroom','Supporting · Classroom system','Builds, runs, verifies, and extends the local BrightClean WordPress environment used for SEO inventory, drafting, QA, and backend-console demonstrations.','Use when the BrightClean WordPress classroom site or plugin needs setup, verification, packaging, or repair. Follow review-first and local-network safety rules.','“Start and verify the BrightClean WordPress classroom environment, then confirm the SEO/GEO workspace is available without changing published content.”','A verified classroom runtime, packaged theme/plugin artifacts, tests, and access instructions.'),
('seo-optimize / static-website-seo-audit','Supporting · Website implementation','Applies practical SEO improvements to websites and audits static HTML assets such as metadata, headings, schema, social cards, robots, sitemap, and links.','Use for bounded implementation after strategy is approved. Provide the project path and scope; review diffs and run build/HTTP checks before deployment.','“Audit this static site, propose the smallest approved SEO fixes, apply them locally, and verify metadata, robots, sitemap, and links.”','A prioritized audit or verified local code changes, depending on the approved scope.')]

doc=Document(); sec=doc.sections[0]; sec.top_margin=Inches(.65); sec.bottom_margin=Inches(.65); sec.left_margin=Inches(.75); sec.right_margin=Inches(.75)
styles=doc.styles
styles['Normal'].font.name='Aptos'; styles['Normal'].font.size=Pt(9.5); styles['Normal'].font.color.rgb=RGBColor.from_string(DARK)
for n,size,color in [('Title',30,BLUE),('Heading 1',21,BLUE),('Heading 2',15,TEAL),('Heading 3',11,DARK)]:
    s=styles[n]; s.font.name='Aptos Display'; s.font.size=Pt(size); s.font.color.rgb=RGBColor.from_string(color); s.font.bold=True
s=styles.add_style('Skill Heading',WD_STYLE_TYPE.PARAGRAPH); s.font.name='Aptos Display'; s.font.size=Pt(14); s.font.bold=True; s.font.color.rgb=RGBColor.from_string(BLUE); s.paragraph_format.space_before=Pt(9); s.paragraph_format.space_after=Pt(1); s.paragraph_format.keep_with_next=True
# Header/footer
header=sec.header.paragraphs[0]; add_run(header,'AI SOLO COMPANY  •  STUDENT FIELD GUIDE',True,TEAL,8); header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
footer=sec.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER; add_run(footer,'AI SEO + GEO Skills  •  Review-first learning edition  |  ',False,GRAY,8)
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)
# Cover
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(65); add_run(p,'AI SEO + GEO',True,BLUE,34)
p=doc.add_paragraph(); add_run(p,'Skills Student Guide',True,TEAL,28)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(12); add_run(p,'What each skill does • When to use it • Prompt examples • Safe workflow',False,DARK,13)
t=doc.add_table(rows=1,cols=1); c=t.cell(0,0); shade(c,BLUE); margins(c,220,220,220,220); p=c.paragraphs[0]; add_run(p,'BRIGHTCLEAN CLASSROOM EDITION\n',True,WHITE,12); add_run(p,'Traditional SEO + Local SEO + Generative Engine Optimization (GEO)',False,WHITE,10)
doc.add_paragraph(); add_callout(doc,'The three rules','Intent before content. Evidence before generation. Review before publishing.',GOLD)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(80); add_run(p,'Prepared for students in the AI Solo Company program',False,GRAY,10); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
doc.add_page_break()
# Intro
h=doc.add_heading('1. How to Read This Guide',level=1)
doc.add_paragraph('A skill is a reusable operating procedure that tells the AI what inputs it needs, what steps to follow, what it must not invent, and what output to produce. Skills are most useful when you provide specific business context and review the result at each decision gate.')
add_callout(doc,'SEO vs. GEO','SEO helps pages become understandable and useful in search. GEO helps verified business information become easy for AI answer systems to retrieve, cite, and summarize. GEO does not guarantee that an AI system will mention your business.',TEAL)
for title,text in [('Traditional SEO','Technical health, search intent, keyword-to-page decisions, useful content, internal links, images, structured data, and measured improvement.'),('Local SEO','Business identity, categories, services, service areas, local pages, citations, Google Business Profile preparation, and location consistency.'),('GEO','Clear entities and facts, conversational questions, evidence-backed answers, source visibility, structured data, and explicit handling of missing information.')]:
    p=doc.add_paragraph(style='Heading 3'); add_run(p,title,True,BLUE,11); doc.add_paragraph(text)

doc.add_heading('2. The Recommended Workflow',level=1)
workflow=['1  AUDIT','2  RESEARCH','3  MAP','4  VERIFY EVIDENCE','5  BRIEF','6  DRAFT','7  QA','8  REVIEW DRAFT','9  MEASURE']
t=doc.add_table(rows=1,cols=len(workflow)); t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,x in enumerate(workflow): shade(t.cell(0,i), BLUE if i%2==0 else TEAL); margins(t.cell(0,i),80,55,80,55); p=t.cell(0,i).paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER; add_run(p,x,True,WHITE,7.2)
doc.add_paragraph('For Local SEO + GEO, add: identity audit → service-area verification → customer-question coverage → schema/citation review → GBP preview → AI-answer readiness test.')

doc.add_heading('3. Quick Selection Table',level=1)
t=doc.add_table(rows=1,cols=3); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'; headers=['Student goal','Start with','Then use']
for i,h in enumerate(headers): shade(t.cell(0,i),BLUE); add_run(t.cell(0,i).paragraphs[0],h,True,WHITE,9); margins(t.cell(0,i)); set_repeat_table_header(t.rows[0])
rows=[('I do not know where to start','ai-seo-orchestrator','The route it selects'),('I need to inspect a website','ai-seo-technical-site-audit','page-inspector'),('I need keyword ideas','keyword-research-workbench','serp-intent-analyzer'),('Should we create a new page?','keyword-page-mapper','Human approval'),('I need safe business claims','evidence-registry','content-brief-builder'),('I need a draft','content-brief-builder','website-seo-content → QA gate'),('I need Local SEO/GEO','brightclean-local-seo-geo-demo','seo-geo-growth or local-service-seo-gbp-launch'),('I need to learn from performance','search-performance-analyzer','conversion-feedback-analyzer')]
for a,b,cx in rows:
    cells=t.add_row().cells
    for i,v in enumerate([a,b,cx]): margins(cells[i]); add_run(cells[i].paragraphs[0],v,i==1,TEAL if i==1 else DARK,8.5)

doc.add_page_break(); doc.add_heading('4. Core SEO Skills',level=1)
doc.add_paragraph('Use these skills as a controlled pipeline. A later-stage skill does not erase the approval or evidence requirements of an earlier stage.')
for i,s in enumerate(skills[:15],1): add_skill(doc,i,*s)

doc.add_page_break(); doc.add_heading('5. Local SEO + GEO Skills',level=1)
add_callout(doc,'Important','A readiness score is a learning indicator—not a ranking, traffic, lead, or revenue prediction.',GOLD)
for i,s in enumerate(skills[15:18],16): add_skill(doc,i,*s)

doc.add_heading('6. Student and Supporting Skills',level=1)
for i,s in enumerate(skills[18:],19): add_skill(doc,i,*s)

doc.add_page_break(); doc.add_heading('7. Reusable Student Prompt Template',level=1)
code='''Use [skill name] for the following project.\n\nBusiness: [name]\nOffer: [service/product]\nAudience: [target customer]\nRegion: [city/market]\nWebsite or files: [URL/path]\nGoal: [specific outcome]\nVerified evidence: [sources/facts]\nConstraints: [draft only, page limit, tone, etc.]\n\nRequirements:\n1. Separate observed facts from hypotheses.\n2. Do not invent metrics, claims, URLs, reviews, locations, or results.\n3. Show missing inputs and limitations.\n4. Stop at approval gates.\n5. Return the expected artifact and the next safe action.'''
t=doc.add_table(rows=1,cols=1); c=t.cell(0,0); shade(c,'F4F7FA'); margins(c,180,180,180,180); add_run(c.paragraphs[0],code,False,DARK,9,font='Aptos Mono')

doc.add_heading('8. BrightClean Practice Assignment',level=1)
assign=[('A. Discovery','Audit the BrightClean site and inspect one service page.'),('B. Research','Build a keyword cluster for “move out cleaning San Jose.”'),('C. Decision','Map the cluster to existing pages and choose CREATE, UPDATE, MERGE, or AVOID.'),('D. Evidence','Build a registry for service area, services, prices, policies, and trust claims.'),('E. Production','Create a brief and review-only draft using approved evidence.'),('F. QA','Run the QA gate and resolve every BLOCK or NEEDS_REVIEW item.'),('G. GEO','Ask “Where does BrightClean operate?” and one deliberately unsupported pricing or availability question.'),('H. Handoff','Save only a review draft; record what would require human approval before publication.')]
for title,text in assign:
    p=doc.add_paragraph(style='Heading 3'); add_run(p,title,True,TEAL,10); add_run(p,' — '+text,False,DARK,10)

doc.add_heading('9. Safety and Quality Checklist',level=1)
checks=['I identified the source for every important claim.','I left unavailable metrics blank instead of guessing.','I checked existing pages before recommending a new page.','I did not treat overlap as proven cannibalization without evidence.','I did not create unsupported city or neighborhood pages.','I kept GBP, citation, schema, and WordPress changes in preview/draft mode.','I demonstrated that the system can say “not verified.”','I did not promise rankings, traffic, leads, or revenue.','I separated draft creation from publication.','I documented limitations and the next human approval.']
for x in checks: doc.add_paragraph('☐  '+x)

doc.add_heading('10. Key Vocabulary',level=1)
terms=[('Search intent','The task a searcher is trying to complete.'),('Keyword cluster','Related queries grouped around one topic and intent.'),('Page map','A decision about which page should own which intent.'),('Evidence registry','A controlled list of claims and their verification status.'),('SERP','The search engine results page observed for a query.'),('GEO','Generative Engine Optimization: improving the clarity, evidence, and retrievability of information for AI answer systems.'),('Citation consistency','Keeping business identity and location details consistent across approved listings.'),('Schema','Structured data that describes page entities; it is not a ranking guarantee.'),('QA gate','A formal PASS, NEEDS_REVIEW, or BLOCK decision before handoff.'),('Review draft','Editable content saved for human review, not automatically published.')]
t=doc.add_table(rows=1,cols=2); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,h in enumerate(['Term','Student-friendly meaning']): shade(t.cell(0,i),BLUE); add_run(t.cell(0,i).paragraphs[0],h,True,WHITE,9); margins(t.cell(0,i))
set_repeat_table_header(t.rows[0])
for a,b in terms:
    c=t.add_row().cells; margins(c[0]); margins(c[1]); add_run(c[0].paragraphs[0],a,True,TEAL,8.5); add_run(c[1].paragraphs[0],b,False,DARK,8.5)

# Metadata and core properties
props=doc.core_properties; props.title='AI SEO + GEO Skills Student Guide'; props.subject='Student guide to reusable SEO, Local SEO, and GEO skills'; props.author='AI Solo Company'; props.keywords='SEO, GEO, local SEO, BrightClean, skills, student guide'
doc.save(OUT)
# Validation
check=Document(OUT)
assert len(check.paragraphs)>100 and len(check.tables)>=8
assert any('AI SEO + GEO' in p.text for p in check.paragraphs)
print(f'Created {OUT} | paragraphs={len(check.paragraphs)} tables={len(check.tables)} skills={len(skills)}')
