#!/usr/bin/env python3
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Class-4-AI-SEO-Concepts-and-BrightClean-Workflow.docx"
NAVY, TEAL, PALE, LIGHT, ORANGE = "173F5F", "138A8A", "EAF5F5", "F4F7FA", "E9783D"
DARK = RGBColor(23, 63, 95)


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn("w:shd")) or OxmlElement("w:shd")
    if shd.getparent() is None:
        tcPr.append(shd)
    shd.set(qn("w:fill"), fill)


def add_field(paragraph, instruction):
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), instruction)
    paragraph._p.append(fld)


def setup(doc):
    for section in doc.sections:
        section.top_margin = Inches(.58); section.bottom_margin = Inches(.58)
        section.left_margin = Inches(.68); section.right_margin = Inches(.68)
        h = section.header.paragraphs[0]
        h.text = "AI SOLO COMPANY · CLASS 4 · AI SEO"
        h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for r in h.runs:
            r.font.size = Pt(8); r.font.bold = True; r.font.color.rgb = DARK
        f = section.footer.paragraphs[0]; f.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = f.add_run("Student Learning Guide  •  "); r.font.size = Pt(8); r.font.color.rgb = RGBColor(95,105,115)
        add_field(f, "PAGE")
    styles = doc.styles
    styles["Normal"].font.name = "Aptos"; styles["Normal"].font.size = Pt(10.5)
    styles["Normal"].paragraph_format.space_after = Pt(5)
    styles["Title"].font.name = "Aptos Display"; styles["Title"].font.size = Pt(30)
    styles["Title"].font.bold = True; styles["Title"].font.color.rgb = DARK
    styles["Subtitle"].font.name = "Aptos"; styles["Subtitle"].font.size = Pt(15)
    styles["Subtitle"].font.color.rgb = RGBColor(19,138,138)
    for n in (1,2,3):
        s = styles[f"Heading {n}"]; s.font.name = "Aptos Display"; s.font.color.rgb = DARK


def heading(doc, text, level=1): doc.add_heading(text, level=level)
def page(doc): doc.add_page_break()

def bullets(doc, items, numbered=False):
    style = "List Number" if numbered else "List Bullet"
    for item in items: doc.add_paragraph(item, style=style)


def callout(doc, label, text, fill=PALE):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0,0); shade(c, fill)
    p = c.paragraphs[0]; r = p.add_run(label + "  "); r.bold = True; r.font.color.rgb = DARK
    p.add_run(text); doc.add_paragraph().paragraph_format.space_after = Pt(0)


def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, text in enumerate(headers):
        c = t.rows[0].cells[i]; shade(c, NAVY)
        r = c.paragraphs[0].add_run(text); r.bold = True; r.font.color.rgb = RGBColor(255,255,255)
    for ridx, row in enumerate(rows):
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value); cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if ridx % 2: shade(cells[i], LIGHT)
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width = Inches(w)
    return t


doc = Document(); setup(doc)

# Cover
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("CLASS 4 STUDENT GUIDE"); r.bold = True; r.font.size = Pt(15); r.font.color.rgb = RGBColor(19,138,138)
p = doc.add_paragraph(); p.style = doc.styles["Title"]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.add_run("AI SEO Concepts\nand the BrightClean Workflow")
p = doc.add_paragraph("How AI supports research, page planning, grounded writing, quality review, WordPress drafts, and measurement", style="Subtitle"); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph("BrightClean San Jose · Fictional classroom business", style="Subtitle").alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph("\n")
callout(doc, "Three class rules", "Intent Before Content  •  Evidence Before Generation  •  Review Before Publishing", "DCEEEF")
doc.add_paragraph("This guide explains modern SEO in practical language and shows how Class 4 students use AI as a controlled assistant—not as an automatic content factory. All BrightClean business examples are fictional classroom data and must not be represented as verified real-world claims.")

page(doc); heading(doc, "1. Learning goals")
doc.add_paragraph("By the end of Class 4, you should be able to explain what SEO is, identify search intent, decide whether to create or update a page, build an evidence-grounded content brief, use AI to draft safely, run an SEO QA check, and prepare a WordPress draft for human review.")
heading(doc, "What you will produce", 2)
bullets(doc, [
    "A business brief describing the audience, service, region, and conversion goal.",
    "An evidence registry that separates verified, needs-verification, and prohibited claims.",
    "A source-labeled keyword research worksheet and keyword-to-page map.",
    "A content brief and one grounded page draft.",
    "An SEO QA report with PASS, NEEDS REVIEW, or BLOCK status.",
    "A WordPress draft or draft screenshot—never an automatic publication.",
    "A two-week measurement plan using Search Console and a conversion signal."
])
heading(doc, "What AI does—and does not do", 2)
table(doc, ["AI can help", "AI must not decide alone"], [
    ("Organize keywords and questions", "Whether a business claim is true"),
    ("Classify likely intent", "Whether a new page should be published"),
    ("Suggest outlines and metadata", "Whether measured SEO data proves causality"),
    ("Draft from approved evidence", "Whether a user inquiry is a confirmed booking"),
    ("Run repeatable QA checks", "Whether content may go live without review"),
])

page(doc); heading(doc, "2. What is SEO?")
doc.add_paragraph("Search Engine Optimization (SEO) is the practice of making a website understandable, accessible, useful, and relevant so that search engines can discover its pages and people can choose the right result. SEO connects a real user need to the most useful page on a website.")
callout(doc, "Simple model", "A person has a task → searches with words → evaluates results → visits a page → completes a useful action.")
heading(doc, "SEO is a system, not a single trick", 2)
table(doc, ["Area", "Purpose", "BrightClean example"], [
    ("Technical SEO", "Help crawlers access and understand the site", "Indexable pages, working links, mobile layout, sitemap"),
    ("On-page SEO", "Make one page clear and relevant", "Title, H1, headings, service details, CTA"),
    ("Content strategy", "Cover useful customer tasks without duplication", "Separate service pages only when intent differs"),
    ("Local SEO", "Connect a business to a geographic need", "San Jose service context and verified service area"),
    ("Authority and trust", "Support claims with reliable evidence", "Policies and business facts from approved sources"),
    ("Measurement", "Learn what to improve", "Queries, impressions, clicks, CTR, conversions"),
])
callout(doc, "Important", "SEO does not guarantee rankings, traffic, leads, or revenue. Search results change, competitors change, and measurement has limits.", "FCE9DF")

page(doc); heading(doc, "3. Search intent: understand the user’s task")
doc.add_paragraph("Search intent is the job a searcher is trying to complete. The same topic may need different pages depending on the intent.")
table(doc, ["Intent", "User goal", "Typical page", "Example query"], [
    ("Informational", "Learn or solve a problem", "Guide, article, FAQ", "how to prepare for move-out cleaning"),
    ("Navigational", "Reach a known brand or page", "Homepage or branded page", "BrightClean San Jose"),
    ("Commercial investigation", "Compare options before acting", "Service/comparison page", "best move-out cleaning san jose"),
    ("Transactional", "Request, buy, book, or contact", "Service/landing page", "move out cleaning san jose quote"),
])
heading(doc, "Intent-to-page fit", 2)
bullets(doc, [
    "Do not answer a service-shopping query with a generic blog post.",
    "Do not force every keyword into a new page.",
    "Review the current search results when live evidence is available; never invent a SERP analysis.",
    "A query can have mixed intent. Record uncertainty rather than pretending the answer is exact."
])
callout(doc, "Class example", "“move out cleaning san jose” is treated as a local commercial/transactional hypothesis. Students still check the existing site and, when available, current search-result evidence.")

page(doc); heading(doc, "4. Keywords, topics, entities, and clusters")
heading(doc, "Keyword", 2)
doc.add_paragraph("A keyword is the word or phrase used to represent a search need. In modern SEO, keywords help us understand language and intent; they are not a density target to repeat unnaturally.")
heading(doc, "Topic and entity", 2)
doc.add_paragraph("A topic is the broader subject a page should cover. An entity is a specific person, place, organization, service, or concept that helps clarify meaning—for example, San Jose, move-out cleaning, apartment, landlord, checklist, or service policy.")
heading(doc, "Keyword cluster", 2)
doc.add_paragraph("A cluster groups queries that can be answered well by the same page. Clustering prevents duplicate pages and helps teams plan one strong resource instead of many thin pages.")
table(doc, ["Candidate query", "Likely cluster", "Possible page"], [
    ("move out cleaning san jose", "Local move-out service", "Move-Out Cleaning in San Jose"),
    ("end of lease cleaning san jose", "Local move-out service", "Same page if intent and offer match"),
    ("move out cleaning checklist", "Preparation information", "Guide or section, depending on depth"),
    ("deep cleaning san jose", "Local deep-clean service", "Existing deep-cleaning page"),
])
callout(doc, "No fake metrics", "If search volume, difficulty, or CPC comes from no connected provider, leave it blank or label it as an unverified classroom hypothesis.", "FCE9DF")

page(doc); heading(doc, "5. Existing pages before new pages")
doc.add_paragraph("Before generating content, compare the keyword cluster with the real website inventory. The decision is one of four actions:")
table(doc, ["Decision", "Meaning", "Example"], [
    ("CREATE", "No suitable page exists and the intent deserves a page", "Create a new service-page draft after approval"),
    ("UPDATE", "A suitable page exists but needs improvement", "Improve the existing move-out page"),
    ("MERGE", "Multiple pages compete or repeat the same task", "Plan a reviewed consolidation; do not delete automatically"),
    ("AVOID", "The page would duplicate content, lack evidence, or provide little value", "Stop generation and document why"),
])
heading(doc, "Cannibalization: use careful language", 2)
doc.add_paragraph("Keyword cannibalization means multiple pages may compete for the same search intent. Similar words alone do not prove the problem. Check page purpose, query data, internal links, and search performance before recommending consolidation.")
callout(doc, "Gate", "Students must obtain approval for CREATE, UPDATE, or MERGE before drafting. AVOID stops content generation.")

page(doc); heading(doc, "6. Evidence before generation")
doc.add_paragraph("An evidence registry records which commercial facts may be used. This prevents AI from inventing attractive but unsupported details.")
table(doc, ["Claim", "Status", "How to use it"], [
    ("BrightClean serves San Jose", "VERIFIED only if supported by approved source", "May use with source reference"),
    ("Specific price or minimum", "NEEDS VERIFICATION unless approved", "Do not publish yet"),
    ("Guaranteed same-day availability", "PROHIBITED/unsupported", "Omit and block if generated"),
    ("Customer review or award", "NEEDS VERIFICATION", "Require authentic source and permission"),
    ("Inquiry equals confirmed booking", "PROHIBITED", "State only that a request was submitted"),
])
heading(doc, "Useful evidence fields", 2)
bullets(doc, [
    "Claim ID and exact wording",
    "Status: VERIFIED, NEEDS VERIFICATION, or PROHIBITED",
    "Source name or source URL",
    "Date checked and owner",
    "Allowed wording and limitations",
    "Pages where the claim may be used"
])
callout(doc, "Rule", "A fluent AI sentence is not evidence. If the source is missing, the claim remains missing.", "FCE9DF")

page(doc); heading(doc, "7. The content brief: plan before drafting")
doc.add_paragraph("A content brief is the approved plan for one page. It keeps the writer—human or AI—aligned with intent, evidence, page type, and business goals.")
table(doc, ["Brief field", "BrightClean classroom example"], [
    ("Primary task", "Help a San Jose resident evaluate move-out cleaning"),
    ("Page type", "Local service page"),
    ("Target cluster", "move-out / end-of-lease cleaning in San Jose"),
    ("Audience", "Renter, homeowner, or property manager preparing for a move"),
    ("Outline", "When useful; scope; preparation; process; policies; FAQ; CTA"),
    ("Required evidence", "Verified service scope, area, contact method, and policies"),
    ("Internal links", "Services, deep cleaning, cleaning tips, contact/inquiry"),
    ("CTA", "Request information or an estimate; do not imply a booking"),
    ("Prohibited claims", "Unverified prices, guarantees, awards, reviews, availability"),
])
heading(doc, "Basic page elements", 2)
bullets(doc, [
    "A clear title tag and one descriptive H1",
    "A useful opening that answers the page’s task",
    "Logical H2/H3 sections and scannable paragraphs",
    "Natural language, entities, questions, and related subtopics",
    "Descriptive internal links",
    "Human-approved image filename, alt text, and caption when appropriate",
    "A truthful CTA and reviewable metadata"
])

page(doc); heading(doc, "8. Using AI for a grounded draft")
doc.add_paragraph("The AI writer receives the approved page-map decision, content brief, and evidence registry. It should generate a small sample first rather than a large batch.")
heading(doc, "Recommended prompt structure", 2)
callout(doc, "Prompt template", "Role + audience task + approved page type + outline + verified evidence + prohibited claims + internal links + CTA boundary + required output format.", LIGHT)
heading(doc, "Drafting controls", 2)
bullets(doc, [
    "Use only approved commercial facts.",
    "Preserve uncertainty and limitations.",
    "Do not manufacture statistics, testimonials, credentials, prices, or availability.",
    "Do not stuff the target phrase into every heading.",
    "Write for a person completing a task, not for a search-engine score.",
    "Keep generated content in a working or draft state."
])
heading(doc, "Bad versus better", 2)
table(doc, ["Bad AI SEO", "Better AI SEO"], [
    ("“BrightClean is San Jose’s #1 cleaner.”", "Describe only verified services and policies."),
    ("Repeat the keyword in every sentence.", "Use natural wording and related concepts."),
    ("Create 50 pages automatically.", "Create or update one approved page, then measure."),
    ("Publish as soon as generation ends.", "Run QA and send a draft for human review."),
])

page(doc); heading(doc, "9. Image SEO with responsible AI vision")
doc.add_paragraph("Images can improve usefulness when they are relevant, optimized, and accessible. AI vision can suggest metadata, but a person must approve observations and wording.")
table(doc, ["Element", "Purpose", "Example"], [
    ("Filename", "Meaningful asset identification", "move-out-cleaning-empty-living-room.jpg"),
    ("Alt text", "Describe the image’s function/content for accessibility", "Empty living room prepared for move-out cleaning"),
    ("Caption", "Add useful visible context", "A cleared living room before a move-out cleaning visit"),
    ("Compression/size", "Improve page performance", "Use an appropriately sized WebP/JPEG"),
])
bullets(doc, [
    "Do not infer mold, hazards, health conditions, cost, duration, or protected attributes from appearance.",
    "Do not upload faces, addresses, documents, or sensitive images for class exercises.",
    "Decorative images may use empty alt text; do not add keywords merely to fill the field.",
    "Alt text should describe the image, not advertise the business."
])

page(doc); heading(doc, "10. SEO QA: the quality gate")
doc.add_paragraph("QA checks the draft against the approved inputs. It does not prove that Google will index or rank the page.")
table(doc, ["QA area", "Questions"], [
    ("Intent", "Does the page complete the user’s task?"),
    ("Evidence", "Can every commercial claim be traced to an approved source?"),
    ("Page mapping", "Does this duplicate or conflict with an existing page?"),
    ("Structure", "Are title, H1, headings, links, and CTA clear?"),
    ("Quality", "Is the content useful, original, natural, and specific?"),
    ("Images", "Are filenames, alt text, captions, privacy, and sizes appropriate?"),
    ("Technical", "Are indexability, canonical, status, mobile, and performance concerns known?"),
    ("Publication", "Is the result still a draft awaiting review?"),
])
table(doc, ["Status", "Meaning", "Next action"], [
    ("PASS", "Meets the approved brief and evidence controls", "Prepare a review draft—not publication"),
    ("NEEDS REVIEW", "A human decision or missing fact remains", "Return to the appropriate artifact"),
    ("BLOCK", "Unsupported claim, unsafe action, or major mismatch", "Stop handoff and correct upstream input"),
])
callout(doc, "Example BLOCK", "The draft says “guaranteed same-day service,” but the evidence registry does not support it. Remove the claim or obtain approved evidence before continuing.", "FCE9DF")

page(doc); heading(doc, "11. WordPress draft handoff")
doc.add_paragraph("The CMS handoff is separate from content generation. Students should be able to show exactly where the draft will go and what will change.")
heading(doc, "Review package", 2)
bullets(doc, [
    "Target WordPress site and page/post type",
    "CREATE or UPDATE decision and target URL",
    "Title, slug, body, excerpt, featured image, and supported SEO fields",
    "Rendered preview and, when updating, a clear comparison/diff",
    "QA report and unresolved limitations",
    "Status set to Draft or Pending Review"
])
callout(doc, "Publication boundary", "QA PASS means “ready for human review.” It does not mean “approved to publish.” Publication is a separate, explicit action.")
heading(doc, "BrightClean classroom flow", 2)
bullets(doc, [
    "Open the WordPress admin and confirm the correct BrightClean destination.",
    "Check the existing page inventory again.",
    "Create or update only the approved draft.",
    "Inspect formatting, links, images, metadata, and mobile presentation.",
    "Capture the Draft ID or screenshot for the assignment."
], numbered=True)

page(doc); heading(doc, "12. Measure, learn, and improve")
doc.add_paragraph("SEO work continues after publication. Measurement helps teams choose an update, investigation, or monitoring action. It does not automatically prove why a metric changed.")
table(doc, ["Measure", "What it tells us", "Caution"], [
    ("Impressions", "How often a page/query appeared", "No impression does not always mean zero demand"),
    ("Clicks", "Visits from search results", "Affected by ranking, title, SERP features, and intent"),
    ("CTR", "Clicks divided by impressions", "Compare similar query/page contexts"),
    ("Average position", "Approximate visibility", "It varies by query, location, device, and time"),
    ("Conversions", "Useful actions such as an inquiry", "Attribution may be incomplete or multi-touch"),
])
heading(doc, "Example two-week plan", 2)
bullets(doc, [
    "GSC: monitor page impressions, query clicks, and CTR separately.",
    "GA4/CRM: monitor one defined inquiry conversion without exposing personal data.",
    "Record dates, page version, source, and limitations.",
    "Choose UPDATE, INVESTIGATE, or MONITOR; do not force a conclusion from sparse data."
])
callout(doc, "Good interpretation", "“CTR decreased during this period” is an observation. “The new title caused the decrease” is a causal claim that needs stronger evidence.")

page(doc); heading(doc, "13. End-to-end Class 4 AI SEO workflow")
table(doc, ["Stage", "Student question", "Artifact / gate"], [
    ("1. Business intake", "Who, what, where, and what useful action?", "business_brief.json"),
    ("2. Evidence", "Which claims are approved?", "evidence_registry.json"),
    ("3. Research", "What tasks and language do people use?", "keyword_research.xlsx"),
    ("4. Intent", "What page type best completes the task?", "Intent hypothesis / SERP evidence"),
    ("5. Mapping", "Does a suitable page already exist?", "CREATE / UPDATE / MERGE / AVOID approval"),
    ("6. Brief", "What exactly should this page do?", "content_brief.json"),
    ("7. Draft", "Can AI write only from approved inputs?", "article_draft.md"),
    ("8. QA", "Is it useful, accurate, safe, and non-duplicative?", "PASS / NEEDS REVIEW / BLOCK"),
    ("9. WordPress", "Where will the human review it?", "Draft ID or screenshot"),
    ("10. Measurement", "What will we observe and when?", "measurement_plan.json"),
])
callout(doc, "Workflow memory", "Business facts → Evidence → Keywords → Intent → Page map → Brief → Grounded draft → QA → WordPress draft → Measurement", "DCEEEF")

page(doc); heading(doc, "14. BrightClean worked example")
callout(doc, "Starting query", "move out cleaning san jose", LIGHT)
bullets(doc, [
    "Intent hypothesis: local commercial/transactional.",
    "Inventory result: an existing /move-out-cleaning-san-jose/ classroom page is present.",
    "Likely decision: UPDATE rather than CREATE, subject to instructor approval.",
    "Evidence need: verified service scope, service area, policies, contact method, and any allowed pricing language.",
    "Brief goal: help a person understand the service, prepare for a visit, and submit an inquiry.",
    "Draft boundary: no invented price, availability, review, guarantee, credential, or booking confirmation.",
    "QA: check intent, facts, overlap, headings, links, image metadata, CTA, and draft status.",
    "Handoff: update a WordPress Draft and preserve the original until review is complete."
])
heading(doc, "Sample outline", 2)
bullets(doc, [
    "H1: Move-Out Cleaning in San Jose",
    "When move-out cleaning may be useful",
    "What the service may include (verified scope only)",
    "How to prepare before the visit",
    "Service-area and policy information",
    "Frequently asked questions",
    "CTA: Request information or an estimate"
])
heading(doc, "Suggested internal links", 2)
bullets(doc, ["General services page", "Deep-cleaning service page", "Cleaning tips", "Inquiry/contact path"])

page(doc); heading(doc, "15. Student workshop")
heading(doc, "Part A — Classify intent", 2)
doc.add_paragraph("For each query, write the likely intent, funnel stage, page type, and uncertainty:")
table(doc, ["Query", "Intent", "Page type", "Notes"], [
    ("how to prepare for move out cleaning", "", "", ""),
    ("deep cleaning san jose", "", "", ""),
    ("BrightClean phone number", "", "", ""),
    ("move out cleaning quote san jose", "", "", ""),
])
heading(doc, "Part B — Make the page-map decision", 2)
doc.add_paragraph("Using the BrightClean page inventory, choose CREATE, UPDATE, MERGE, or AVOID. Record your evidence and request approval before drafting.")
heading(doc, "Part C — Build an evidence registry", 2)
doc.add_paragraph("Classify at least eight claims. Include at least two NEEDS VERIFICATION and one PROHIBITED claim.")
heading(doc, "Part D — Draft and QA", 2)
bullets(doc, [
    "Create one approved content brief.",
    "Generate a short sample from the brief and evidence registry.",
    "Plant or identify one unsupported claim and show that QA blocks it.",
    "Revise the draft, rerun QA, and prepare a WordPress draft handoff."
], numbered=True)

page(doc); heading(doc, "16. Common mistakes and corrections")
table(doc, ["Mistake", "Why it fails", "Correction"], [
    ("Starting with “write an article”", "Intent and page fit are unknown", "Research and map first"),
    ("Inventing volume/difficulty", "False precision", "Name the source or leave null"),
    ("Creating a page for every keyword", "Thin content and duplication", "Cluster by shared intent"),
    ("Calling overlap cannibalization", "Insufficient evidence", "Inspect purpose and performance"),
    ("Treating AI prose as a source", "Fluency is not verification", "Use an evidence registry"),
    ("Optimizing keyword density", "Encourages unnatural copy", "Prioritize task completion and clarity"),
    ("Publishing automatically", "Skips factual and business review", "Draft → QA → human approval"),
    ("Claiming SEO guarantees", "Rankings are not controllable", "State goals, evidence, and limitations"),
])

page(doc); heading(doc, "17. Knowledge check")
questions = [
    "Why should search intent be identified before writing content?",
    "What is the difference between a keyword and a keyword cluster?",
    "When would UPDATE be better than CREATE?",
    "Why is similar wording not enough to prove cannibalization?",
    "What belongs in an evidence registry?",
    "What does QA PASS permit—and what does it not permit?",
    "Why should unsupported keyword metrics remain blank or labeled as hypotheses?",
    "Give one observation and one unjustified causal conclusion from SEO measurement."
]
bullets(doc, questions, numbered=True)
heading(doc, "Short answer key", 2)
bullets(doc, [
    "Intent determines the correct page type and the task the page must complete.",
    "A keyword is a query phrase; a cluster groups queries one page can satisfy.",
    "UPDATE is better when a suitable page already exists.",
    "Cannibalization needs page-purpose and performance evidence, not word overlap alone.",
    "Claims, statuses, sources, allowed wording, dates, owners, and limitations.",
    "PASS allows review-draft handoff; it does not authorize publication.",
    "Unlabeled estimates create false evidence and misleading decisions.",
    "Observation: clicks changed. Unsupported causality: one edit definitely caused the change."
])

page(doc); heading(doc, "18. Glossary")
table(doc, ["Term", "Student-friendly definition"], [
    ("Canonical URL", "The preferred URL for substantially similar content."),
    ("Conversion", "A useful action, such as a qualified inquiry."),
    ("Crawl / index", "Discovery of content / storage and eligibility for retrieval."),
    ("CTR", "Clicks divided by impressions."),
    ("Entity", "A specific person, place, organization, service, or concept."),
    ("Evidence registry", "A controlled list of claims, sources, statuses, and allowed wording."),
    ("H1", "The main visible heading that describes the page."),
    ("Internal link", "A link between pages on the same website."),
    ("Keyword cluster", "Queries that can be satisfied by one page because they share intent."),
    ("Metadata", "Information such as title and description used to describe a page."),
    ("Search intent", "The task a searcher is trying to complete."),
    ("SERP", "Search engine results page."),
    ("Sitemap", "A machine-readable list that helps discovery of site URLs."),
    ("Slug", "The URL path segment identifying a page."),
    ("Structured data", "Machine-readable markup describing content; not a ranking guarantee."),
])

page(doc); heading(doc, "19. Final submission checklist")
bullets(doc, [
    "Business, audience, region, and conversion goal are defined.",
    "Keyword and SERP evidence identify their sources and limitations.",
    "The real page inventory was checked before recommending CREATE.",
    "CREATE / UPDATE / MERGE / AVOID was explicitly approved.",
    "Commercial claims trace to the evidence registry.",
    "The brief matches intent and the approved page type.",
    "The draft contains no invented prices, reviews, credentials, availability, or guarantees.",
    "Internal links and image metadata are useful and human-reviewed.",
    "SEO QA returns an explained status.",
    "WordPress content remains Draft or Pending Review.",
    "The measurement plan separates observations from causal conclusions.",
    "No API keys, private analytics IDs, personal CRM data, or sensitive images are submitted."
])
callout(doc, "Remember", "Good AI SEO is controlled decision-making with evidence—not faster mass publishing.", "DCEEEF")

doc.core_properties.title = "Class 4 AI SEO Concepts and BrightClean Workflow"
doc.core_properties.subject = "Student guide to evidence-grounded AI SEO"
doc.core_properties.author = "AI Solo Company"
doc.save(OUT)
print(OUT)
