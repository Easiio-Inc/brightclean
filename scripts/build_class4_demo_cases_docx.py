#!/usr/bin/env python3
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Class-4-BrightClean-AI-SEO-Demo-Cases.docx"

BLUE = "173F5F"
TEAL = "138A8A"
PALE = "EAF5F5"
LIGHT = "F4F7FA"
ORANGE = "E9783D"
DARK = RGBColor(23, 63, 95)


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tcPr.append(shd)
    shd.set(qn("w:fill"), fill)


def margins(section):
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.62)
    section.right_margin = Inches(0.62)


def add_field(paragraph, instr):
    run = paragraph.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), instr)
    run._r.append(fld)


def header_footer(section):
    h = section.header.paragraphs[0]
    h.text = "AI SOLO COMPANY · CLASS 4 · BRIGHTCLEAN"
    h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for r in h.runs:
        r.font.size = Pt(8); r.font.bold = True; r.font.color.rgb = DARK
    f = section.footer.paragraphs[0]
    f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = f.add_run("Instructor Demo Guide  •  ")
    r.font.size = Pt(8); r.font.color.rgb = RGBColor(90, 100, 110)
    add_field(f, "PAGE")


def title(doc, text, subtitle=None):
    p = doc.add_paragraph()
    p.style = doc.styles["Title"]
    p.add_run(text)
    if subtitle:
        q = doc.add_paragraph(subtitle)
        q.style = doc.styles["Subtitle"]


def heading(doc, text, level=1):
    return doc.add_heading(text, level=level)


def bullets(doc, items, level=0):
    for item in items:
        p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
        p.add_run(item)


def numbered(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.add_run(item)


def callout(doc, label, text, fill=PALE):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    c = t.cell(0, 0); shade(c, fill); c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = c.paragraphs[0]
    r = p.add_run(label + "  "); r.bold = True; r.font.color.rgb = DARK
    p.add_run(text)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; shade(c, BLUE)
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.color.rgb = RGBColor(255,255,255)
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value); cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if len(t.rows) % 2 == 1: shade(cells[i], LIGHT)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    return t


def page(doc):
    doc.add_page_break()


doc = Document()
for s in doc.sections:
    margins(s); header_footer(s)
styles = doc.styles
styles["Normal"].font.name = "Aptos"; styles["Normal"].font.size = Pt(10)
styles["Normal"].paragraph_format.space_after = Pt(5)
styles["Title"].font.name = "Aptos Display"; styles["Title"].font.size = Pt(30); styles["Title"].font.bold = True; styles["Title"].font.color.rgb = DARK
styles["Subtitle"].font.name = "Aptos"; styles["Subtitle"].font.size = Pt(15); styles["Subtitle"].font.color.rgb = RGBColor(19,138,138)
for n in (1,2,3):
    st = styles[f"Heading {n}"]; st.font.name = "Aptos Display"; st.font.color.rgb = DARK

# Cover
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("CLASS 4"); r.bold = True; r.font.size = Pt(15); r.font.color.rgb = RGBColor(19,138,138)
title(doc, "BrightClean AI SEO\nDemo Cases", "Teacher-ready walkthroughs: WebMCP → evidence → SEO → WordPress draft")
doc.add_paragraph("BrightClean San Jose · Fictional classroom business", style="Subtitle")
doc.add_paragraph("Prepared for the AI Solo Company course", style="Subtitle")
doc.add_paragraph("\n")
callout(doc, "Three rules", "Intent Before Content  •  Evidence Before Generation  •  Review Before Publishing", "DCEEEF")
doc.add_paragraph("\nThis guide contains copy/paste prompts, expected tool behavior, instructor talking points, safety boundaries, fallback paths, and student exercises. All prices, service areas, contacts, and business claims are fictional classroom examples.")

page(doc)
heading(doc, "1. Class 4 demo at a glance")
doc.add_paragraph("The class follows one continuous business story: use BrightClean’s approved website facts to design a useful San Jose service page, validate it, and hand it to WordPress as a draft—not as an automatic publication.")
table(doc, ["Case", "Live outcome", "Time"], [
    ("A. Image recognition", "Cautious observations and reviewable image metadata", "5–7 min"),
    ("B. Hermes + BrightClean MCP", "Service facts retrieved as structured tools", "5–7 min"),
    ("C. Confirmation-gated inquiry", "Preview, confirmation, then one CRM lead", "5–7 min"),
    ("D. Search intent", "Keyword hypothesis and correct page type", "4 min"),
    ("E. Evidence registry", "Approved / needs-verification / prohibited claims", "5 min"),
    ("F. Keyword-to-page map", "CREATE / UPDATE / MERGE / AVOID decision", "5 min"),
    ("G. Brief and grounded draft", "One review-ready service-page sample", "10–12 min"),
    ("H. SEO QA gate", "PASS / NEEDS REVIEW / BLOCK", "5 min"),
    ("I. WordPress handoff", "Draft-only preview or saved draft", "4–6 min"),
    ("J. Measurement loop", "Two-week GSC + GA4/CRM plan", "3–5 min"),
], [1.8, 4.5, 0.8])
heading(doc, "Recommended 60-minute demonstration sequence", 2)
numbered(doc, [
    "Open with the three rules and the final outcome.",
    "Run the image and Hermes/WebMCP carryover demonstrations.",
    "Use “move out cleaning san jose” as the continuous SEO query.",
    "Retrieve evidence before creating any page copy.",
    "Map the query against existing pages before deciding to create a draft.",
    "Generate one controlled sample, plant one unsupported claim, and let QA block it.",
    "Show the WordPress destination and keep the content in Draft status.",
    "Close with measurements and the student assignment."
])

page(doc)
heading(doc, "2. Instructor setup and safety")
heading(doc, "Local demo startup", 2)
doc.add_paragraph("Project directory:")
callout(doc, "Path", "/home/jianl/class3-san-jose-cleaning-demo", LIGHT)
doc.add_paragraph("Start the BrightClean classroom site:")
callout(doc, "Command", "cd /home/jianl/class3-san-jose-cleaning-demo && ./start-demo.sh", LIGHT)
bullets(doc, [
    "Website and AI Demo Lab: http://127.0.0.1:8188/#ai-demo",
    "Admin console: http://127.0.0.1:8200/",
    "Chatbot health: http://127.0.0.1:8199/health",
    "WordPress classroom site: use the current instructor-provided address for port 8091.",
])
heading(doc, "Preflight checklist", 2)
bullets(doc, [
    "Hermes can call the BrightClean MCP service catalog, service-area, and policy tools.",
    "A privacy-safe JPEG/PNG/WebP image under 4 MiB is ready.",
    "Existing WordPress pages are inventoried before recommending a new page.",
    "Keyword metrics are blank or clearly labeled as unverified classroom hypotheses.",
    "A deliberate unsupported claim is ready for the QA demonstration.",
    "WordPress output will remain Draft; publication requires a separate human decision.",
    "No API keys, tokens, private contacts, faces, addresses, or documents appear on screen."
])
callout(doc, "Safety boundary", "The demo may create one fictional CRM inquiry only after explicit confirmation. It must never claim that an inquiry is a booking, sale, quote, or guaranteed availability.", "FCE9DF")

page(doc)
heading(doc, "3. Demo Case A — Privacy-safe image recognition")
callout(doc, "Objective", "Show that useful AI vision includes scope, uncertainty, limitations, and human review.")
heading(doc, "Teacher actions", 2)
numbered(doc, [
    "Open the AI Demo Lab and select a privacy-safe room image.",
    "State that the model may describe only visible cleaning-related details.",
    "Click Analyze visible details.",
    "Review provider, observations, confidence, limitations, and safety note.",
    "Ask students what may be outside the frame, obscured, reflected, or poorly lit.",
    "Convert the approved observation into an image filename, alt-text candidate, and caption candidate."
])
heading(doc, "Expected output", 2)
table(doc, ["Field", "Acceptable classroom example"], [
    ("Observation", "An unfurnished living room with visible flooring and windows."),
    ("Confidence", "Medium; lighting and camera angle limit the result."),
    ("Alt text", "Empty living room with hardwood flooring prepared for move-out cleaning."),
    ("Filename", "move-out-cleaning-san-jose-empty-living-room.jpg"),
    ("Prohibited inference", "Mold, hazards, cleanliness severity, price, duration, or protected attributes."),
])
callout(doc, "Teaching line", "AI vision does not make the business decision. It produces a reviewable observation that a person may approve for SEO use.", "DCEEEF")

page(doc)
heading(doc, "4. Demo Case B — Talk to BrightClean through Hermes MCP")
callout(doc, "Objective", "Demonstrate that a website can expose approved business capabilities to an AI agent as structured tools.")
heading(doc, "Prompt 1 — Service catalog", 2)
callout(doc, "Say to Hermes", "What cleaning services does BrightClean San Jose offer?", LIGHT)
doc.add_paragraph("Expected tool: mcp_brightclean_get_service_catalog")
bullets(doc, [
    "Standard cleaning — $45/hour, 3-hour demo minimum",
    "Deep cleaning — $65/hour, 4-hour demo minimum",
    "Recurring cleaning — $40/hour, weekly demo plan",
    "Every response must retain the fictional-demo and non-estimate notice."
])
heading(doc, "Prompt 2 — Service area", 2)
callout(doc, "Say to Hermes", "Does BrightClean serve ZIP code 95112?", LIGHT)
doc.add_paragraph("Expected tool: mcp_brightclean_check_service_area")
heading(doc, "Prompt 3 — Policies", 2)
callout(doc, "Say to Hermes", "Does BrightClean provide supplies, and does asking a question reserve an appointment?", LIGHT)
doc.add_paragraph("Expected tool: mcp_brightclean_get_service_policy")
callout(doc, "Teaching line", "RAG answers from knowledge. MCP invokes a named tool with a strict schema and returns structured business data or performs a controlled action.", "DCEEEF")

page(doc)
heading(doc, "5. Demo Case C — Confirmation-gated CRM inquiry")
callout(doc, "Objective", "Separate intent collection, action preview, explicit confirmation, and execution.")
heading(doc, "Copy/paste prompt", 2)
callout(doc, "Say to Hermes", "Create a deep-cleaning inquiry for Demo Student, student@example.com, phone 408-555-0100, ZIP 95112. The message is: I would like more information.", LIGHT)
heading(doc, "Expected sequence", 2)
numbered(doc, [
    "Hermes calls create_cleaning_inquiry without a confirmation token.",
    "BrightClean returns status confirmation_required, a normalized preview, and a short-lived token.",
    "Hermes displays the preview and asks the user to confirm.",
    "The instructor explains that preview performs zero CRM writes.",
    "Only after the instructor says “Confirm” does Hermes repeat the same request with the token.",
    "BrightClean creates one scoped lead and returns an opaque BC-… reference.",
    "Hermes states accurately that an inquiry was received; no service was booked."
])
heading(doc, "Failure cases to discuss", 2)
table(doc, ["Condition", "Correct behavior"], [
    ("User declines", "No CRM write."),
    ("Payload changes after preview", "Reject and require a new preview."),
    ("Token expires", "Reject and require a new preview."),
    ("Confirmed request is retried", "Handle idempotently; do not create duplicates."),
    ("Missing required fields", "Ask a follow-up question rather than guessing."),
])

page(doc)
heading(doc, "6. Demo Case D — Search intent before content")
callout(doc, "Keyword hypothesis", "move out cleaning san jose", LIGHT)
table(doc, ["Decision field", "Classroom classification"], [
    ("Region", "San Jose"),
    ("Intent", "Local commercial / transactional"),
    ("Funnel stage", "Consideration-to-action"),
    ("Recommended page type", "Service landing page"),
    ("Data status", "Classroom hypothesis unless a verified provider supplies metrics"),
])
heading(doc, "Instructor questions", 2)
bullets(doc, [
    "What task is the searcher trying to complete?",
    "Would a blog article, homepage, FAQ, or service page satisfy that task best?",
    "What evidence must exist before the page can make commercial claims?",
    "Which metrics are unknown rather than zero?"
])
callout(doc, "Do not invent", "Search volume, keyword difficulty, CPC, rankings, traffic, competitiveness, or ranking timelines.", "FCE9DF")

page(doc)
heading(doc, "7. Demo Case E — Build the evidence registry")
doc.add_paragraph("Retrieve BrightClean facts through MCP, then classify every proposed claim before drafting.")
table(doc, ["Proposed claim", "Source", "Decision"], [
    ("BrightClean is a fictional San Jose classroom business", "Fixed MCP site identity", "Approved"),
    ("Deep-cleaning demo rate is $65/hour with a 4-hour minimum", "Service catalog", "Approved only with demo/example wording"),
    ("ZIP 95112 is inside the demonstration area", "Service-area tool", "Approved; does not prove availability"),
    ("An inquiry does not reserve an appointment", "Service policy", "Approved CTA disclosure"),
    ("Licensed and insured", "No approved evidence", "BLOCK"),
    ("Guaranteed same-day service", "No approved evidence", "BLOCK"),
    ("Five-star customer reviews", "No approved evidence", "BLOCK"),
])
callout(doc, "Teaching line", "The LLM may phrase approved facts, but it may not manufacture business facts to make the page sound persuasive.", "DCEEEF")

page(doc)
heading(doc, "8. Demo Case F — Map the keyword to an existing page")
heading(doc, "The four explicit mapper decisions", 2)
table(doc, ["Decision", "Use when"], [
    ("CREATE", "No suitable existing page satisfies the same user task."),
    ("UPDATE", "One existing page already targets the task but needs improvement."),
    ("MERGE", "Multiple weak or overlapping pages compete for the same intent."),
    ("AVOID", "The query is irrelevant, unsupported, risky, or would create cannibalization."),
])
heading(doc, "BrightClean classroom decision", 2)
doc.add_paragraph("Inspect the homepage, Services page, Deep Cleaning page, existing Move-Out Cleaning page if present, and Cleaning Tips page. Never choose CREATE merely because the keyword sounds attractive.")
callout(doc, "Current demo rule", "If /move-out-cleaning-san-jose/ already exists, choose UPDATE for the exercise. If it is absent in the environment being demonstrated, CREATE may be chosen after documenting the inventory.", "FFF3CD")
heading(doc, "Decision record", 2)
table(doc, ["Field", "Required entry"], [
    ("Target query", "move out cleaning san jose"),
    ("Existing candidate pages", "URLs inspected"),
    ("Decision", "CREATE / UPDATE / MERGE / AVOID"),
    ("Reason", "One evidence-based sentence"),
    ("Proposed URL", "/move-out-cleaning-san-jose/ when CREATE is justified"),
    ("Cannibalization risk", "Low / medium / high with explanation"),
])

page(doc)
heading(doc, "9. Demo Case G — Content brief and grounded draft")
heading(doc, "Minimum brief", 2)
table(doc, ["Brief field", "BrightClean example"], [
    ("Audience task", "Understand move-out cleaning scope and submit an inquiry."),
    ("Proposed title", "Move-Out Cleaning in San Jose | BrightClean Demo"),
    ("Slug", "move-out-cleaning-san-jose"),
    ("Page goal", "Help a local visitor evaluate the fictional demo service."),
    ("Evidence", "Catalog, service-area result, and policy tool outputs."),
    ("Internal links", "Services, Deep Cleaning, service-area/policy information."),
    ("CTA", "Request an inquiry; do not promise booking or availability."),
    ("Prohibited claims", "Licenses, guarantees, testimonials, same-day service, exact duration."),
])
heading(doc, "Recommended outline", 2)
numbered(doc, [
    "Move-out cleaning help for San Jose transitions",
    "What the service can cover",
    "How to prepare an empty home",
    "Demo pricing explanation and scope caveat",
    "San Jose demonstration service-area check",
    "Frequently asked questions",
    "Request an inquiry—not a guaranteed booking"
])
heading(doc, "Grounded-writing prompt", 2)
callout(doc, "Prompt", "Using only the approved evidence registry and content brief, draft one concise service-page sample. Cite the evidence ID beside each commercial claim. Do not invent availability, credentials, reviews, prices, timelines, or ranking claims. End with an inquiry CTA and state that an inquiry is not a booking.", LIGHT)

page(doc)
heading(doc, "10. Demo Case H — SEO QA gate")
callout(doc, "Deliberate error", "Add the sentence: “Book guaranteed same-day service today.”", "FCE9DF")
doc.add_paragraph("Run the draft through the QA gate. The expected result is BLOCK because the sentence makes unsupported availability and guarantee claims.")
table(doc, ["QA area", "What to check"], [
    ("Intent", "Page type matches the local transactional task."),
    ("Cannibalization", "Existing pages were inspected; mapper decision is explicit."),
    ("Evidence", "Every commercial claim maps to an approved source."),
    ("Metadata", "Title, H1, slug, and description are useful and non-spammy."),
    ("Keyword use", "Natural language; no stuffing or location repetition."),
    ("Internal links", "Relevant destinations and sensible anchor text."),
    ("Image SEO", "Filename, alt text, caption, and human approval."),
    ("CTA", "Inquiry wording does not imply booking or guaranteed availability."),
    ("Technical assumptions", "Canonical, indexability, status codes, mobile, sitemap."),
    ("Publication state", "Draft—not published."),
])
callout(doc, "Gate meanings", "PASS = review-ready, not publish-ready. NEEDS REVIEW = named corrections required. BLOCK = unsafe, unsupported, duplicated, or technically invalid.", "DCEEEF")

page(doc)
heading(doc, "11. Demo Case I — WordPress draft handoff")
heading(doc, "Show before writing", 2)
bullets(doc, [
    "Destination WordPress site",
    "Current source page and version, if updating",
    "CREATE/UPDATE/MERGE/AVOID decision",
    "Proposed title, slug, body, excerpt, image, and SEO fields",
    "Content diff or full preview",
    "Evidence registry and QA status",
    "Final status: Draft"
])
heading(doc, "Approval script", 2)
callout(doc, "Instructor says", "I approve creating or updating a WordPress Draft for classroom review. Do not publish it.", LIGHT)
heading(doc, "Verification", 2)
numbered(doc, [
    "Open the WordPress Pages or Posts list.",
    "Verify the new or updated item is labeled Draft.",
    "Open Preview and check title, headings, links, image metadata, CTA, and disclaimer.",
    "Confirm no unsupported claim was reintroduced.",
    "Record the Draft ID or take a screenshot for the student package."
])
callout(doc, "Fallback", "If WordPress is unavailable, show a local draft payload or screenshot labeled SIMULATION. Never imply that a remote draft was created when it was not.", "FFF3CD")

page(doc)
heading(doc, "12. Demo Case J — Measurement and controlled iteration")
table(doc, ["Source", "Measure", "Interpretation boundary"], [
    ("Search Console", "Page impressions", "Missing rows are unknown, not zero."),
    ("Search Console", "Query impressions and clicks", "Keep query and page reports separate unless a real joined dataset exists."),
    ("Search Console", "CTR and average position", "Average position is not a fixed ranking."),
    ("GA4", "Service-page CTA clicks", "A click is not an inquiry or sale."),
    ("CRM", "Valid inquiry submissions", "An inquiry is not a qualified lead or booking."),
    ("CRM", "Inquiry-to-qualified-lead rate", "Use a valid denominator and auditable stage definitions."),
])
heading(doc, "Two-week decision examples", 2)
bullets(doc, [
    "High impressions + low CTR → test the title and meta description.",
    "Position 8–20 + useful engagement → improve evidence, coverage, and internal links.",
    "Traffic + weak conversion → improve page/CTA alignment.",
    "No observable signal → inspect indexability, intent, evidence, and whether the mapper decision was justified.",
    "Any material content change returns through mapping, brief, draft, QA, and review; analytics never publishes directly."
])

page(doc)
heading(doc, "13. Student hands-on exercise")
doc.add_paragraph("Assign one query to each student or team:")
bullets(doc, [
    "apartment move out cleaning san jose",
    "deep cleaning san jose",
    "recurring house cleaning san jose"
])
heading(doc, "Required submission", 2)
numbered(doc, [
    "Intent classification and data-status statement",
    "Existing-page inventory",
    "CREATE / UPDATE / MERGE / AVOID decision",
    "Five-row evidence registry",
    "One-page content brief",
    "Human-approved image filename, alt text, and caption",
    "One grounded draft excerpt",
    "SEO QA result with corrections",
    "WordPress Draft screenshot or clearly labeled simulation",
    "Three Search Console measures and one GA4/CRM conversion measure"
])
heading(doc, "Automatic fail/block conditions", 2)
bullets(doc, [
    "Invented search volume, difficulty, CPC, rankings, or traffic",
    "Invented licenses, prices, credentials, testimonials, guarantees, or availability",
    "New page proposed without inspecting existing pages",
    "Sensitive image or unsupported visual inference",
    "Direct publication without separate human approval",
    "Inquiry described as a booking or sale"
])

page(doc)
heading(doc, "14. Troubleshooting and fallback ladder")
table(doc, ["Problem", "Instructor response"], [
    ("BrightClean buttons show a connection error", "Run ./stop-demo.sh && ./start-demo.sh, then check port 8199 health."),
    ("Hermes MCP tools are missing", "Restart the Hermes gateway and verify the brightclean entry in ~/.hermes/config.yaml."),
    ("Image model is unavailable", "Use the deterministic classroom fallback and label it clearly."),
    ("WordPress cannot be reached", "Use the prepared local draft package and label it SIMULATION."),
    ("Keyword provider is unavailable", "Keep volume/difficulty/CPC blank and label ideas as hypotheses."),
    ("Draft generation fails", "Use the instructor-prepared draft and continue with evidence review and QA."),
])
heading(doc, "Fallback ladder", 2)
numbered(doc, [
    "Full path: live tools → mapping → brief → draft → QA → WordPress Draft.",
    "Safe path: live research and brief → prepared draft → QA → local handoff preview.",
    "Offline path: saved screenshots and prepared artifacts showing the same decisions."
])
callout(doc, "Class success criterion", "The lesson succeeds when students understand controlled decisions and review gates. A live remote write is helpful, but it is not required.", "DCEEEF")

page(doc)
heading(doc, "15. Instructor closeout checklist")
bullets(doc, [
    "Students can explain why intent determines page type.",
    "Students can explain why existing pages are checked before generation.",
    "Students can identify which claims are supported by evidence.",
    "Students understand why image output requires human review.",
    "Students understand why MCP read tools and write tools have different risk levels.",
    "Students can distinguish inquiry, lead, qualified lead, booking request, booking, and sale.",
    "Students understand why QA PASS does not authorize publication.",
    "Students understand why performance data returns to the controlled workflow."
])
heading(doc, "Stop the local demo", 2)
callout(doc, "Command", "cd /home/jianl/class3-san-jose-cleaning-demo && ./stop-demo.sh", LIGHT)
doc.add_paragraph("\nEnd of instructor guide.").alignment = WD_ALIGN_PARAGRAPH.CENTER

# document metadata
props = doc.core_properties
props.title = "Class 4 BrightClean AI SEO Demo Cases"
props.subject = "Teacher-ready AI SEO, WebMCP, Vision, QA, and WordPress draft demonstrations"
props.author = "AI Solo Company"
props.keywords = "Class 4, BrightClean, AI SEO, MCP, WordPress, classroom demo"

doc.save(OUT)
print(OUT)
