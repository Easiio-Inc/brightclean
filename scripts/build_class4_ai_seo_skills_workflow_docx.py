#!/usr/bin/env python3
"""Build the Class 4 AI SEO skills selection and workflow student guide."""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Class-4-AI-SEO-Skills-How-to-Select-and-Use-the-Workflow.docx"
NAVY, TEAL, PALE, LIGHT, ORANGE = "173F5F", "138A8A", "EAF5F5", "F4F7FA", "E9783D"
DARK = RGBColor(23, 63, 95)

def shade(cell, fill):
    pr = cell._tc.get_or_add_tcPr(); shd = pr.find(qn("w:shd"))
    if shd is None: shd = OxmlElement("w:shd"); pr.append(shd)
    shd.set(qn("w:fill"), fill)

def field(p, code):
    e=OxmlElement("w:fldSimple"); e.set(qn("w:instr"),code); p._p.append(e)

def setup(doc):
    sec=doc.sections[0]; sec.top_margin=Inches(.62); sec.bottom_margin=Inches(.62); sec.left_margin=Inches(.7); sec.right_margin=Inches(.7)
    h=sec.header.paragraphs[0]; h.text="AI SOLO COMPANY · CLASS 4 · MODULAR AI SEO SKILLS"; h.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    for r in h.runs: r.font.size=Pt(8); r.font.bold=True; r.font.color.rgb=DARK
    f=sec.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER; f.add_run("Practitioner Guide  •  ").font.size=Pt(8); field(f,"PAGE")
    s=doc.styles; s["Normal"].font.name="Aptos"; s["Normal"].font.size=Pt(10); s["Normal"].paragraph_format.space_after=Pt(5)
    s["Title"].font.name="Aptos Display"; s["Title"].font.size=Pt(29); s["Title"].font.bold=True; s["Title"].font.color.rgb=DARK
    s["Subtitle"].font.name="Aptos"; s["Subtitle"].font.size=Pt(14); s["Subtitle"].font.color.rgb=RGBColor(19,138,138)
    for n in (1,2,3): s[f"Heading {n}"].font.name="Aptos Display"; s[f"Heading {n}"].font.color.rgb=DARK

def page(d): d.add_page_break()
def H(d,t,n=1): d.add_heading(t,level=n)
def bullets(d,items,number=False):
    for x in items: d.add_paragraph(x,style="List Number" if number else "List Bullet")
def callout(d,label,text,fill=PALE):
    t=d.add_table(rows=1,cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; c=t.cell(0,0); shade(c,fill)
    p=c.paragraphs[0]; r=p.add_run(label+"  "); r.bold=True; r.font.color.rgb=DARK; p.add_run(text); d.add_paragraph().paragraph_format.space_after=Pt(0)
def table(d,headers,rows):
    t=d.add_table(rows=1,cols=len(headers)); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,x in enumerate(headers):
        c=t.rows[0].cells[i]; shade(c,NAVY); r=c.paragraphs[0].add_run(x); r.bold=True; r.font.color.rgb=RGBColor(255,255,255)
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        for i,x in enumerate(row): cells[i].text=str(x); cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER; shade(cells[i],LIGHT if ri%2 else "FFFFFF")
    return t

def prompt(d,text): callout(d,"TRY THIS PROMPT",text,"DCEEEF")

d=Document(); setup(d)
# cover
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run("CLASS 4 · STUDENT + PRACTITIONER GUIDE"); r.bold=True; r.font.size=Pt(14); r.font.color.rgb=RGBColor(19,138,138)
p=d.add_paragraph(style="Title"); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run("AI SEO Skills\nHow to Select and Use the Workflow")
p=d.add_paragraph("A modular, evidence-first operating guide using BrightClean San Jose",style="Subtitle"); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_paragraph("Fictional classroom business · Review-first WordPress handoff · GSC/GA4 learning loop",style="Subtitle").alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_paragraph("\n")
callout(d,"OPERATING RULE","Intent before content  •  Evidence before generation  •  Review before publishing","DCEEEF")
d.add_paragraph("This guide teaches how to route an SEO task through the smallest valid set of Class 4 skills. It is not a promise of rankings, traffic, leads, or revenue. BrightClean facts and examples are classroom data unless an approved source verifies them. Detailed GEO belongs in Class 5.")

page(d); H(d,"How to use this guide")
d.add_paragraph("Start with the request, not with a favorite tool. Use the route selector to identify prerequisites, then move artifacts through explicit gates. In class, one team member can act as operator, one as evidence owner, and one as reviewer.")
H(d,"Learning outcomes",2); bullets(d,["Explain why an orchestrator routes work instead of doing every task itself.","Select a single-skill route, an optimization route, or the full create/update workflow.","Name the required input and reusable artifact for each skill.","Apply approval gates and stop conditions without skipping ahead to writing.","Create a reviewable WordPress draft and a measured improvement plan.","Separate observed facts, measured data, interpretation, and classroom hypotheses."])
H(d,"Contents",2); bullets(d,["1. Skill thinking and the orchestrator","2. Route selector and prerequisites","3. Discovery and research modules","4. Strategy and evidence modules","5. Production and review modules","6. Measurement modules","7. BrightClean end-to-end walkthrough","8. WordPress handoff and measurement","9. Safety, troubleshooting, exercise, checklists, glossary"])
callout(d,"SCOPE","Class 4 covers traditional SEO operations. Mention GEO only as a handoff topic for Class 5; do not blend the curricula.","FCE9DF")

page(d); H(d,"1. Think in skills, artifacts, and gates")
d.add_paragraph("A skill is a focused procedure with declared inputs and outputs. A skill should not silently make decisions owned by another skill. For example, a writer should not decide that a new page deserves to exist; the page mapper makes that decision after inventory review.")
table(d,["Concept","Meaning","Classroom example"],[
("Skill","A bounded task with a repeatable method","Inspect one page or build one brief"),("Route","An ordered set of skills chosen for a request","UPDATE route: inspect → measure → map → brief → draft → QA"),("Artifact","A durable handoff in JSON/Markdown or a platform draft","keyword_page_map.json"),("Gate","A required approval or status before proceeding","Approve CREATE/UPDATE/MERGE/AVOID"),("Stop condition","A reason not to continue","Unsupported commercial claim or duplicate target"),("Reviewer","A human accountable for the next boundary","Teacher, editor, site owner")])
H(d,"The orchestrator’s job",2)
d.add_paragraph("`class4/ai-seo-orchestrator` interprets the request, checks prerequisites, selects the smallest safe route, names missing inputs, preserves artifacts, and pauses at approval boundaries. It does not replace specialist analysis and never publishes automatically.")
callout(d,"CORE FLOW","Inspect → research → analyze intent → inventory/map → approve decision → register evidence → approve brief → draft → QA → save review draft → analyze feedback")
prompt(d,"Act as `class4/ai-seo-orchestrator`. Goal: improve BrightClean’s move-out cleaning visibility in San Jose. List the smallest safe route, required inputs, expected artifacts, approval gates, and stop conditions. Do not draft or publish.")

page(d); H(d,"2. Select the route before running skills")
table(d,["User request","Recommended route","Do not do yet"],[
("Why is this page weak?","Page inspector; optionally performance analyzer","Rewrite before facts and intent are checked"),("What should we target?","Keyword workbench → SERP intent analyzer → page mapper","Create a page from model suggestions alone"),("Should we make a new page?","Site inventory/page mapper; research first if needed","Assume CREATE"),("Write or improve this page","Evidence registry → brief builder → writer → QA gate","Publish directly"),("Audit the whole small site","Technical site audit → page inspector for priority pages","Claim complete coverage when crawl is limited"),("Improve links","Internal-link planner using real inventory","Invent URLs or force exact-match anchors"),("Optimize an image","Image optimizer using visible image/page context","Stuff keywords into alt text"),("What changed after launch?","Search performance analyzer + conversion feedback analyzer","Claim causality from correlation"),("Run everything safely","Orchestrator full route","Skip approval gates")])
H(d,"Prerequisite test",2); bullets(d,["Business brief: audience, service, region, conversion goal, known constraints.","Access: URL/local HTML, site inventory, approved records, and analytics only when authorized.","Evidence status: what is verified, needs verification, or prohibited?","Baseline: date range, comparison period, page/query scope, and annotations for site changes.","Owner: who approves the page decision, brief, QA result, and WordPress draft?"])
callout(d,"SMALLEST VALID ROUTE","Do not run thirteen skills because they exist. Use only the modules needed to answer the request safely.")

page(d); H(d,"3. Discovery & research skills")
table(d,["Exact skill name","Use when","Required input","Primary artifact"],[
("`class4/ai-seo-page-inspector`","You need facts and prioritized findings for one URL/local page","Page source; optional target, audience, location, goal","page_audit.json + readable report"),
("`class4/ai-seo-keyword-research-workbench`","You need source-labeled opportunities and clusters","Business brief, seed terms, available providers","keyword_research.json"),
("`class4/ai-seo-serp-intent-analyzer`","Current results can clarify intent and format","Query, locale/device/time, retrieved results","serp_intent.json"),
("`class4/ai-seo-technical-site-audit`","You need site-level crawl/indexability evidence","Start URL/sitemap and crawl limits","technical_site_audit.json")])
H(d,"Page inspector: observe before interpreting",2); bullets(d,["Capture status/redirect, canonical, robots/indexability, title, description, H1–H3, main content, links, images, schema, and conversion elements.","Separate extracted page facts from recommendations. Every finding needs page evidence.","Use Critical/High/Medium/Low priority and end with PASS, NEEDS REVIEW, or BLOCK.","Performance/mobile checks are conditional on available tools; state when they were not measured."])
prompt(d,"Run `class4/ai-seo-page-inspector` on the supplied BrightClean page. Separate observed facts from interpretation; assess intent fit for a San Jose move-out cleaning shopper; cite page evidence; return prioritized findings and status. Do not edit the page.")
H(d,"Keyword workbench: source labels are mandatory",2)
d.add_paragraph("Record source, observed_at, and confidence for each metric or observation. If no provider supplies search volume, CPC, or difficulty, leave the field blank. Model-generated phrases are hypotheses, not measured demand.")
table(d,["Field","Good entry","Bad entry"],[
("volume","Blank; provider not connected","1,300 (guessed)"),("source","GSC export, 2026-11-01 to 2026-11-28","AI research"),("intent","Commercial/transactional hypothesis, medium confidence","Definitely transactional"),("cluster","Move-out local service; rationale recorded","Grouped because words look similar")])

page(d); H(d,"Discovery modules: practical details")
H(d,"SERP intent analyzer",2); bullets(d,["Treat results as time-, location-, and device-sensitive observations.","Record dominant and mixed intent, common page formats, local/video/forum/shopping features, freshness, and gaps.","If current results were not retrieved, label the analysis a hypothesis; do not imply a live SERP check.","Use this module when intent is ambiguous—not automatically for every familiar query."])
H(d,"Technical site audit",2); bullets(d,["Check status codes, redirects, canonicals, robots, sitemaps, indexability, duplicates, headings, broken links, structured data, and crawl/sitemap differences.","State crawl boundary, authentication limits, JavaScript-rendering limits, robots restrictions, and sample size.","An orphan page is only supported when crawl, sitemap, and known inventory evidence are adequate.","Escalate priority pages to the single-page inspector for deeper intent/content review."])
H(d,"Discovery exit criteria",2); table(d,["Ready to continue when…","Stop or qualify when…"],[
("Page facts are captured with evidence","Page cannot be accessed or rendered"),("Keyword observations have source/confidence","Metrics have no provider"),("Intent has confidence and limitations","No current SERP evidence is available"),("Inventory scope is documented","Crawl coverage is incomplete")])

page(d); H(d,"4. Strategy & evidence skills")
table(d,["Exact skill name","Decision or output"],[
("`class4/ai-seo-keyword-page-mapper`","Inventory + CREATE / UPDATE / MERGE / AVOID per opportunity"),
("`class4/ai-seo-evidence-registry`","Claim-level VERIFIED / NEEDS VERIFICATION / PROHIBITED controls"),
("`class4/ai-seo-content-brief-builder`","Approved writing plan tied to map and evidence"),
("`class4/ai-seo-internal-link-planner`","Real source/destination recommendations with placement rationale"),
("`class4/ai-seo-image-optimizer`","Reviewable filename, alt, caption, format/dimension, page mapping")])
H(d,"Page mapping is the bridge",2)
d.add_paragraph("The mapper compares opportunities with the current inventory. Similar vocabulary alone does not prove cannibalization; inspect purpose, intent, page type, links, and available query performance.")
table(d,["Decision","Use it when","Gate consequence"],[
("CREATE","No suitable page exists and demand/task merits a distinct page","Approve target URL and brief before drafting"),("UPDATE","An existing page is the best intent match but needs improvement","Preserve URL unless a reviewed migration says otherwise"),("MERGE","Pages substantially duplicate the same task","Human reviews consolidation and redirect plan"),("AVOID","Thin, unsupported, duplicate, or strategically weak opportunity","Stop content generation; record rationale")])
prompt(d,"Use `class4/ai-seo-keyword-page-mapper` with the supplied inventory and source-labeled research. For every cluster return CREATE, UPDATE, MERGE, or AVOID, target URL/slug, overlap warning, rationale, confidence, and internal-link notes. Never recommend CREATE without checking existing pages.")

page(d); H(d,"Evidence registry and brief builder")
H(d,"Claim-level evidence",2); table(d,["Claim example","Status","Allowed treatment"],[
("BrightClean serves San Jose","VERIFIED only with approved source","Use approved wording and source reference"),("Exact price or minimum","NEEDS VERIFICATION unless approved","Omit or visibly flag outside publishable copy"),("Guaranteed same-day availability","PROHIBITED if unsupported","Block and remove"),("Customer review/award","NEEDS VERIFICATION","Require authentic source and permission"),("Inquiry means confirmed booking","PROHIBITED","Say only that a request was submitted")])
bullets(d,["Useful fields: claim ID, category, exact claim, source, status, owner, reviewed date, allowed wording, limitations, permitted pages.","A fluent sentence is not evidence. A copied competitor claim is not BrightClean evidence.","Downstream writing consumes only approved wording; QA checks draft claims against the registry."])
H(d,"Brief builder",2)
d.add_paragraph("A brief translates an approved map decision into acceptance criteria: audience task, page type, primary/supporting terms, title/slug/H1, outline, questions, entities, approved/prohibited claims, links, images, CTA, metadata, and supported schema recommendation.")
prompt(d,"Build a BrightClean content brief with `class4/ai-seo-content-brief-builder` from the approved UPDATE decision and evidence registry. Include required evidence, prohibited claims, internal links, CTA wording, metadata, schema conditions, and testable QA acceptance criteria. Do not write the full page.")
H(d,"Links and images",2); bullets(d,["The internal-link planner must use a real inventory. Recommend source, destination, anchor concept, context, and rationale—never an invented URL.","The image optimizer describes the visible image’s purpose/context. Decorative images may use empty alt; alt text is not a keyword container.","Do not infer identity, sensitive attributes, location, certification, or results from an image."])

page(d); H(d,"5. Production & review skills")
table(d,["Skill/layer","Purpose","Boundary"],[
("`web-development/website-seo-content`","Draft from the approved brief and evidence","Writing layer; cannot authorize a new page"),
("`class4/ai-seo-qa-gate`","Deterministic pre-handoff validation","Returns PASS / NEEDS REVIEW / BLOCK"),
("`marketing/seo-workspace-blog-draft`","Create a review-only CMS/workspace draft","Never automatic publication"),
("`marketing/seo-keyword-content-excel`","Bulk, checkpointed, review-ready production","Only after approved mapping; sample first")])
H(d,"Drafting contract",2); bullets(d,["Use only approved claims and faithful paraphrases.","Write for the user task, not keyword density. Keep headings descriptive and language natural.","Match CTA to the real workflow: an inquiry or quote request is not a booking.","Recommend schema only when visible content supports it.","Mark unresolved placeholders so they cannot be mistaken for publishable facts."])
H(d,"QA gate outcomes",2); table(d,["Status","Meaning","Next action"],[
("PASS","No blocking issue; acceptance criteria met","May create a review draft"),("NEEDS REVIEW","Non-blocking editorial or judgment issue remains","Human resolves/accepts before handoff"),("BLOCK","Unsupported claim, wrong intent/page, unsafe schema, duplicate target, or publication attempt","Return to owning artifact/skill; do not hand off")])
prompt(d,"Run `class4/ai-seo-qa-gate` against this draft, approved brief, page map, evidence registry, and inventory. Cite evidence for every finding; check claims, intent, metadata, headings, stuffing, duplication, links, images, schema, CTA, and publication state. Return PASS, NEEDS REVIEW, or BLOCK.")

page(d); H(d,"6. Measurement skills")
table(d,["Exact skill name","Evidence","Useful decisions"],[
("`class4/ai-seo-search-performance-analyzer`","Google Search Console query and page data","CTR tests, positions roughly 8–20, mismatch, decline, UPDATE candidates"),
("`class4/ai-seo-conversion-feedback-analyzer`","GA4 landing/events plus CRM outcome definitions","CTA/content friction hypotheses and lead-quality review")])
H(d,"GSC discipline",2); bullets(d,["Keep query and page reports separate; do not incorrectly join aggregated rows.","Record property, filters, date range, comparison period, timezone, search type, and data freshness.","High impressions plus low CTR suggests an investigation, not a guaranteed title fix.","Average position is contextual, not a precise rank. Cannibalization signals require human review."])
H(d,"GA4/CRM discipline",2); bullets(d,["Define visit, engaged session, form start, inquiry, qualified lead, quote, booking, and sale separately.","Check tracking before interpreting zero events.","Use landing-page and event observations to propose tests, not causal claims.","Respect consent, authorization, minimization, and retention rules; avoid exporting unnecessary personal data."])
table(d,["Question","Data view","Cautious conclusion"],[
("Do snippets need review?","GSC page/query impressions, clicks, CTR","Candidate for title/description test"),("Does traffic act?","GA4 landing page and configured events","Observed event rate; tracking limitations stated"),("Are inquiries useful?","CRM qualified outcomes by agreed definition","Lead-quality signal, not automatic SEO attribution"),("What next?","Combined evidence and annotations","Prioritized hypothesis with owner and review date")])
callout(d,"NO GUARANTEES","Recommendations are hypotheses. Search systems, competitors, seasonality, tracking, and user behavior change.","FCE9DF")

page(d); H(d,"7. BrightClean end-to-end walkthrough")
d.add_paragraph("Scenario: the team asks, “Should BrightClean create a San Jose move-out cleaning page, and can AI prepare it?” The orchestrator refuses to jump directly to copy.")
steps=[
("1. Frame","Record audience, service, San Jose region, inquiry goal, owners, constraints. Artifact: business_brief.json."),
("2. Inspect","Inspect relevant existing service pages. Capture page facts and limitations. Artifact: page_audit.json."),
("3. Research","Expand seed terms and questions with source/confidence labels; leave unavailable metrics blank. Artifact: keyword_research.json."),
("4. Validate intent","If needed, observe current SERP patterns for locale/device/time; label uncertainty. Artifact: serp_intent.json."),
("5. Inventory/map","Compare clusters with every known relevant URL. Choose CREATE, UPDATE, MERGE, or AVOID. Artifact: keyword_page_map.json."),
("GATE A","Human approves the decision and target URL. AVOID stops; MERGE requires migration review."),
("6. Register evidence","Approve service/location/process/CTA claims; quarantine unsupported price, guarantee, review, and credential claims. Artifact: evidence_registry.json."),
("7. Build brief","Specify purpose, outline, claims, links, image needs, metadata, schema condition, CTA, and acceptance tests. Artifact: content_brief.json."),
("GATE B","Human approves the brief and confirms unresolved facts are excluded."),
("8. Draft","Generate grounded copy from the approved artifacts. Artifact: page_draft.md or HTML."),
("9. QA","Compare draft to brief, map, registry, and inventory. Artifact: seo_qa_report.json."),
("GATE C","Only PASS—or resolved and explicitly accepted NEEDS REVIEW—moves to CMS handoff. BLOCK returns upstream."),
("10. Handoff","Create a WordPress draft, read it back, verify title/slug/content/status, and assign a reviewer. Never auto-publish."),
("11. Measure","After an agreed learning window, analyze GSC and GA4/CRM with annotations. Artifact: measurement_recommendations.json.")]
table(d,["Stage","Action and handoff"],steps)

page(d); H(d,"BrightClean artifact examples")
table(d,["Artifact","Minimum useful fields","Example value"],[
("business_brief.json","audience, service, region, goal, constraints","San Jose mover; move-out cleaning; inquiry"),
("page_audit.json","observations, evidence, severity, status","H1 observed; CTA wording needs review"),
("keyword_research.json","query, source, date, confidence, intent, cluster","“move out cleaning san jose”; classroom hypothesis"),
("keyword_page_map.json","cluster, URL, decision, rationale, confidence","UPDATE /services/move-out-cleaning/ if inventory supports"),
("evidence_registry.json","claim, source, status, allowed wording","Service area claim: needs verification"),
("content_brief.json","task, outline, claims, links, CTA, tests","Do not state a confirmed booking"),
("seo_qa_report.json","finding evidence, severity, outcome","BLOCK unsupported guarantee"),
("measurement_recommendations.json","window, observation, limitation, action","Test title; no ranking promise")])
H(d,"Example approval note",2)
callout(d,"APPROVAL RECORD","Decision: UPDATE. Target: existing move-out service URL. Approved by: site owner. Scope: metadata, service explanation, preparation section, verified San Jose wording, inquiry CTA. Excluded: prices, guarantees, testimonials, and awards until verified. Publication: WordPress draft only.")
H(d,"What changes if the mapper says CREATE?",2); bullets(d,["Confirm no suitable URL already serves the task.","Approve slug and navigation/internal-link plan.","Require enough verified, distinctive value for a useful page.","Keep the same evidence, brief, QA, and review-first boundaries."])

page(d); H(d,"8. Review-first WordPress handoff")
bullets(d,["Prerequisite: QA outcome and reviewer decision are recorded.","Create with status Draft; do not use Publish as a convenience.","Transfer only approved title, slug, excerpt, body, links, media fields, and supported schema settings.","Read the saved draft back. Verify status, permalink preview, headings, formatting, links, images/alt text, CTA, and accidental placeholders.","Record draft ID/URL, artifact versions, creator, reviewer, and handoff time.","Publishing is a separate human-reviewed action with permissions and final preview."])
table(d,["Handoff check","Pass condition"],[
("Status","Draft—not published, scheduled, or public"),("Content fidelity","Saved body matches approved draft"),("Claims","Every commercial claim maps to approved evidence"),("Links/media","Destinations exist; alt/captions reflect context"),("SEO fields","Title/description/slug are reviewable and not truncated blindly"),("Schema","Visible content supports the selected type"),("CTA","Accurately describes inquiry/quote workflow"),("Ownership","Named reviewer and next action")])
callout(d,"ROLLBACK","If a handoff is wrong, keep it non-public, preserve evidence, correct the source artifact, rerun QA, and replace the draft deliberately. Do not patch around a BLOCK result.","FCE9DF")

page(d); H(d,"9. Safety rules and common failure modes")
table(d,["Risk","Preventive rule","Fallback"],[
("Invented metrics","Require provider/source/date; blanks are valid","Label hypothesis and continue without metric"),("Unsupported business claim","Use evidence registry and QA claim check","Remove or return to evidence owner"),("Duplicate page","Inventory before CREATE","Choose UPDATE/MERGE/AVOID with review"),("Stale/live SERP confusion","Record locale/device/time and retrieval status","Describe analysis as a hypothesis"),("Incomplete crawl","Declare scope and technical limits","Sample priority pages; do not claim completeness"),("Wrong schema","Match visible content and eligibility","Omit schema recommendation"),("Keyword stuffing","Optimize task coverage and natural language","Rewrite; QA again"),("Invented internal URL","Use real inventory only","Flag missing destination"),("Privacy leakage","Minimize analytics/CRM fields and access","Aggregate/redact; seek authorization"),("Premature publication","Draft-only handoff and status read-back","Unpublish/escalate if permissions allow; document incident"),("False causality","Use observations, annotations, and hypotheses","Run a controlled test or state uncertainty")])
H(d,"Troubleshooting by symptom",2); bullets(d,["No keyword provider: proceed with source-labeled site/GSC evidence and classroom hypotheses; leave numeric metrics blank.","Conflicting intent signals: record mixed intent, lower confidence, and ask for human judgment or better current evidence.","No analytics events: validate instrumentation before declaring no conversions.","QA repeatedly blocks: fix the owning artifact (registry, map, or brief), not just the sentence.","WordPress unavailable: produce a versioned handoff package or screenshot-ready local draft; do not claim a CMS draft exists.","Skill output is incomplete: preserve partial evidence, list missing fields, and stop dependent stages."])

page(d); H(d,"10. Student lab: route, build, review")
d.add_paragraph("Teams receive a BrightClean business brief, a small URL inventory, one page export, a classroom keyword sheet, and a limited evidence packet. The goal is a defensible workflow—not maximum content volume.")
H(d,"Assignment",2); bullets(d,["Select and justify the smallest safe route.","Produce a source-labeled research set and an inventory-backed page decision.","Build a five-claim evidence registry with all three statuses represented.","Create a content brief with acceptance criteria.","Draft one section plus metadata and CTA—not an unsupported full sales promise.","Run the QA gate and respond to its result.","Prepare a draft-only WordPress handoff checklist.","Define a two-week learning plan using GSC plus one configured behavior/conversion signal."],True)
H(d,"Deliverables",2); table(d,["Deliverable","Minimum acceptance criteria"],[
("Route card","Request, skills, prerequisites, artifacts, gates, stop conditions"),("Research packet","Sources/dates/confidence; no invented metrics"),("Page map","Inventory evidence and one approved decision"),("Evidence registry","Claim status, source, wording, owner/limitation"),("Brief + sample draft","Aligned intent, approved claims, links/CTA"),("QA report","Evidence per finding and valid status"),("Measurement card","Baseline, window, views, limitations, next decision")])
H(d,"Reflection questions",2); bullets(d,["Which step prevented the largest risk?","What evidence would change your page decision?","Where did the model sound more certain than the data?","What belongs to Class 5 GEO rather than this workflow?","What must a human approve before the draft can become public?"])

page(d); H(d,"11. Operator checklists")
H(d,"Before starting",2); bullets(d,["□ Restate the user task and success condition.","□ Select the smallest valid route.","□ Confirm authorization and data scope.","□ Name artifact owners and reviewers.","□ Record unavailable tools/data as limitations."])
H(d,"Before drafting",2); bullets(d,["□ Research is source-labeled; unavailable metrics are blank.","□ Relevant URLs were inventoried.","□ CREATE/UPDATE/MERGE/AVOID is approved.","□ Claims have statuses and allowed wording.","□ Brief includes intent, outline, links, CTA, exclusions, and acceptance tests."])
H(d,"Before WordPress handoff",2); bullets(d,["□ QA result permits handoff.","□ Unsupported claims/placeholders are absent.","□ Links, images, metadata, CTA, and schema were checked.","□ CMS action is Draft only.","□ Saved draft was read back and assigned to a reviewer."])
H(d,"Before measurement review",2); bullets(d,["□ Property, filters, dates, timezone, and comparison are recorded.","□ Query and page GSC reports remain distinct.","□ GA4/CRM event definitions and tracking health are known.","□ Site changes and seasonality are annotated.","□ Recommendations are framed as tests/hypotheses, not guarantees."])

page(d); H(d,"12. Glossary")
terms=[
("Artifact","A reusable output passed between skills."),("Canonical","A signal identifying the preferred URL among similar pages."),("Cannibalization","Potential competition between pages serving substantially the same search task; requires evidence."),("Confidence","How strongly available evidence supports an interpretation."),("Conversion","A specifically defined action; an inquiry is not automatically a booking."),("Crawl","Automated discovery and retrieval of pages within stated limits."),("Evidence registry","Claim-level source and permission record."),("Gate","Human approval or machine status required before continuing."),("GSC","Google Search Console; search performance and indexing evidence with aggregation limits."),("GA4","Google Analytics 4; configured behavior/event evidence, subject to tracking and consent."),("Indexability","Whether signals permit a page to be considered for indexing; not a guarantee of indexing."),("Intent","The task a searcher is trying to complete."),("Orchestrator","The router that selects skills, checks prerequisites, preserves handoffs, and enforces gates."),("Page map","Assignment of keyword/topic opportunities to existing or proposed URLs."),("Schema","Structured data that must match visible content and applicable guidelines."),("SERP","Search engine results page; observations vary by time, place, device, and personalization."),("Stop condition","A risk or missing prerequisite that prevents the next stage."),("WordPress draft","A non-public CMS object awaiting human review."),("GEO","Generative Engine Optimization; reserved for detailed treatment in Class 5.")]
table(d,["Term","Plain-language meaning"],terms)

page(d); H(d,"Quick-reference route card")
table(d,["Need","Start here","Then, if needed"],[
("One-page diagnosis","page inspector","brief → draft → QA"),("Opportunity discovery","keyword workbench","SERP intent → mapper"),("New page decision","keyword-page mapper","evidence → brief"),("Site health","technical site audit","inspect priority pages"),("Links/images","internal-link planner / image optimizer","QA"),("Safe content","evidence registry → brief builder","writer → QA → draft handoff"),("Post-launch learning","search performance analyzer","conversion feedback analyzer → UPDATE route"),("Unclear multi-step request","orchestrator","smallest valid routed workflow")])
callout(d,"FINAL REMINDER","No fabricated metrics. No unsupported claims. No invented URLs. No automatic publication. No ranking guarantees. GEO depth waits for Class 5.","FCE9DF")
d.add_paragraph("End of guide · BrightClean San Jose is a fictional classroom example.").alignment=WD_ALIGN_PARAGRAPH.CENTER

d.core_properties.title="Class 4 AI SEO Skills: How to Select and Use the Workflow"
d.core_properties.subject="Classroom and practitioner guide to modular, evidence-first AI SEO skills"
d.core_properties.author="AI Solo Company"
d.save(OUT)
print(OUT)
