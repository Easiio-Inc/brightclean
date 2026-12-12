from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from pathlib import Path

OUT = Path('/home/jianl/class3-san-jose-cleaning-demo/docs/class5/AI-Solo-Company-Class-5-Demo-Script.docx')
OUT.parent.mkdir(parents=True, exist_ok=True)

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.65)
sec.bottom_margin = Inches(0.65)
sec.left_margin = Inches(0.75)
sec.right_margin = Inches(0.75)

NAVY = '16324F'; BLUE = '1677C8'; TEAL = '0C8A83'; PALE = 'EAF5FB'; LIGHT = 'F3F6F8'; GOLD = 'F2B84B'; RED = 'B42318'; WHITE = 'FFFFFF'; DARK = '243447'; GRAY = '5F6B76'

styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos')
styles['Normal'].font.size = Pt(10.5)
styles['Normal'].font.color.rgb = RGBColor.from_string(DARK)
styles['Normal'].paragraph_format.space_after = Pt(5)
styles['Normal'].paragraph_format.line_spacing = 1.08
for n, size, color in [('Title', 28, NAVY), ('Heading 1', 18, NAVY), ('Heading 2', 14, BLUE), ('Heading 3', 11.5, TEAL)]:
    s = styles[n]; s.font.name = 'Aptos Display'; s._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos Display'); s.font.size = Pt(size); s.font.bold = True; s.font.color.rgb = RGBColor.from_string(color)
    s.paragraph_format.space_before = Pt(10); s.paragraph_format.space_after = Pt(5)

for name, color in [('Teacher Says', BLUE), ('Demo Action', TEAL), ('Teaching Point', NAVY), ('Safety Note', RED)]:
    s = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    s.font.name = 'Aptos'; s._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos'); s.font.size = Pt(10.5)
    s.font.bold = name != 'Teacher Says'; s.font.italic = name == 'Teacher Says'; s.font.color.rgb = RGBColor.from_string(color)
    s.paragraph_format.left_indent = Inches(0.18); s.paragraph_format.right_indent = Inches(0.12); s.paragraph_format.space_before = Pt(4); s.paragraph_format.space_after = Pt(6)

def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tcPr.append(shd)

def set_cell_text(cell, text, bold=False, color=DARK, size=9.5):
    cell.text = ''
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text); r.bold = bold; r.font.name = 'Aptos'; r.font.size = Pt(size); r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def label_box(label, text, color=BLUE, style='Teacher Says'):
    t = doc.add_table(rows=1, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    t.columns[0].width = Inches(1.25); t.columns[1].width = Inches(5.9)
    set_cell_text(t.cell(0,0), label, True, WHITE, 9); shade(t.cell(0,0), color)
    set_cell_text(t.cell(0,1), text, False, DARK, 10); shade(t.cell(0,1), PALE if color != RED else 'FDECEC')
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

def bullets(items, level=0):
    for item in items:
        p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2'); p.add_run(item)

def number_list(items):
    for item in items:
        p = doc.add_paragraph(style='List Number'); p.add_run(item)

def code_block(text):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    shade(t.cell(0,0), 'EEF1F4'); p = t.cell(0,0).paragraphs[0]; p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text); r.font.name = 'Consolas'; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(DARK)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

# Title page
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(55)
r = p.add_run('AI SOLO COMPANY'); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = RGBColor.from_string(TEAL)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Class 5 Demo Script'); r.bold = True; r.font.size = Pt(30); r.font.color.rgb = RGBColor.from_string(NAVY)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Local SEO + GEO'); r.bold = True; r.font.size = Pt(23); r.font.color.rgb = RGBColor.from_string(BLUE)
p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run('Help Local Customers—and AI—Find Your Business'); r.italic = True; r.font.size = Pt(14); r.font.color.rgb = RGBColor.from_string(GRAY)

t = doc.add_table(rows=4, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
for i,(a,b) in enumerate([('Demo business','BrightClean San Jose'),('Recommended length','15–20 minutes'),('Platform','WordPress + Hermes'),('Audience','AI Solo Company students')]):
    set_cell_text(t.cell(i,0), a, True, WHITE); shade(t.cell(i,0), NAVY)
    set_cell_text(t.cell(i,1), b); shade(t.cell(i,1), LIGHT)

doc.add_paragraph()
label_box('WORKSPACE', 'BrightClean → Local SEO & GEO\nhttp://172.18.50.150:8091/wp-admin/admin.php?page=brightclean-local-seo-geo', TEAL)
p = doc.add_paragraph('Instructor note: The WSL IP address can change after WSL restarts. All classroom data is fictional and the workflow is review-first.', style='Safety Note')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()

# Overview
doc.add_heading('1. Learning Objectives', level=1)
doc.add_paragraph('By the end of the demonstration, students should understand how Hermes can:')
number_list([
    'Audit a website’s local business information and identify missing evidence.',
    'Identify local SEO and Generative Engine Optimization (GEO) improvements.',
    'Map customer searches to existing pages before proposing new pages.',
    'Answer customer questions using verified, cited evidence.',
    'Refuse to invent unsupported business information.',
    'Prepare FAQs, structured data, and Google Business Profile content for review.',
    'Modify a locally developed website only after human approval.',
    'Build, test, and verify changes before publication.'
])

doc.add_heading('2. Core Concepts', level=1)
doc.add_heading('Local SEO', level=2)
doc.add_paragraph('Local SEO helps a business appear when customers search for a service in a specific place—for example, “house cleaning San Jose,” “move-out cleaning near me,” or “office cleaning company in San Jose.”')
doc.add_heading('GEO', level=2)
doc.add_paragraph('In this class, GEO means Generative Engine Optimization. GEO helps ChatGPT, Gemini, Perplexity, and AI-powered search systems understand and accurately describe a business.')
bullets(['Who is the business?', 'What services does it provide?', 'Where does it operate?', 'What does each service include?', 'How can a customer request service?', 'What evidence supports each answer?'])
label_box('KEY MESSAGE', 'Traditional SEO helps a page get discovered. GEO helps an AI system understand the business well enough to provide an accurate, evidence-backed answer.', NAVY)

doc.add_heading('3. Pre-Class Checklist', level=1)
bullets(['BrightClean WordPress is running.', 'The instructor can sign in as a WordPress administrator.', 'BrightClean → Local SEO & GEO opens successfully.', 'The fictional sample loader is available.', 'The workspace is reset to its initial state.'])
label_box('TEACHER SAYS', 'Today’s BrightClean information is fictional classroom data. We will not modify Google, publish a page, or contact an external AI service. Everything remains review-first.', BLUE)

# Demo flow
doc.add_heading('4. Live Demonstration Script', level=1)

doc.add_heading('Opening — Establish the Business Problem', level=2)
doc.add_paragraph('Suggested time: 1–2 minutes')
label_box('TEACHER SAYS', 'BrightClean has a website, but simply having a website does not mean that Google, Bing, ChatGPT, Gemini, or Perplexity can understand the business correctly.', BLUE)
label_box('TEACHER SAYS', 'A customer might ask, “Who provides move-out cleaning in San Jose?” Another might ask an AI assistant, “Where does BrightClean operate?” If the website does not provide clear, consistent answers, search engines and AI systems may overlook or misunderstand the business.', BLUE)
label_box('TEACHER SAYS', 'Today, Hermes will act as a Local Visibility Agent. It will inspect evidence, identify improvements, prepare reviewable content, and show how approved changes could be implemented in a local website project.', BLUE)
code_block('Website → Hermes audit → SEO/GEO recommendations → Human review\n→ Local website modification → Build and browser verification → Optional publication')
label_box('TEACHING POINT', 'Hermes does not jump directly from an idea to publishing. It gathers evidence, proposes changes, and waits for approval.', NAVY)

doc.add_heading('Open the Workspace', level=2)
label_box('DEMO ACTION', 'Open BrightClean → Local SEO & GEO, then click “Load Fictional Sample.”', TEAL)
label_box('TEACHER SAYS', 'The workspace organizes the workflow into eight slices. We begin with business facts, then examine customer intent, content coverage, AI answers, FAQs, business listings, structured data, and AI-search readiness.', BLUE)

slices = [
('Slice 1 — Business Identity Audit','2 minutes','Run the Business Identity Audit. Point to Confirmed, Unconfirmed, Demo/Unverified, and Missing statuses.',
 ['Before optimizing anything, Hermes must determine what is actually true.','A generic writing tool may fill in a missing phone number, service area, price, or business hour. This system marks missing evidence instead of inventing a complete answer.'],
 'What problems could occur if the website, Google Business Profile, and Yelp list different hours or service areas?',
 'Evidence comes before optimization.'),
('Slice 2 — Local Keyword and Intent Map','2 minutes','Run the Local Keyword & Intent Map. Highlight service-plus-city, near-me, informational, transactional, comparison, and conversational queries.',
 ['Customers have different intentions: discovery, comparison, or requesting a quote.','Hermes checks existing pages before recommending a new page and does not invent search volume or keyword difficulty.'],
 'Would you rather strengthen one relevant page or create five nearly identical city pages?',
 'Use UPDATE, CREATE, MERGE, and AVOID decisions. Existing pages come before new pages.'),
('Slice 3 — Service and Location Coverage','2 minutes','Run Service & Location Coverage. Show confirmed San Jose evidence and an unconfirmed neighboring location.',
 ['Local businesses often want a page for every nearby city, but the business must genuinely serve those locations.','An unconfirmed service area must not generate a location-page recommendation.'],
 'What should we verify before creating a page for another city?',
 'Local relevance must represent real operational coverage; avoid thin doorway pages.'),
('Slice 4 — GEO Answer Readiness','2–3 minutes','Ask: “Where does BrightClean operate?” Show “San Jose.” and its Homepage fixture citation. Then ask: “Does BrightClean offer same-day cleaning for $99?”',
 ['The system did not merely produce a plausible answer; it connected the answer to evidence.','The second question should remain unsupported because price and same-day availability are not verified. A refusal is a good result.'],
 'Why is an evidence-backed refusal safer than a confident but unsupported answer?',
 'GEO is not about producing the most content. It makes accurate answers easy to retrieve.'),
('Slice 5 — FAQ Builder','2 minutes','Generate a review preview for “What areas does BrightClean serve?” Show the question, proposed answer, citations, and approval state.',
 ['A customer question can become useful website content, but it should not be automatically published.','Approval requires every citation to exist, be confirmed, and support the complete answer. Changing relevant inputs invalidates the old preview.'],
 'Which questions support discovery, evaluation, and conversion?',
 'Strong FAQs help customers and AI systems only when they are useful and evidence-backed.'),
('Slice 6 — Google Business Profile Assistant','1–2 minutes','Generate the GBP review package. Show the description draft, services, category candidates, service-area checklist, photos, posts, Q&A, and review-request copy.',
 ['Hermes can prepare a review package, but it does not claim that Google was updated.','A draft is not an external update. A human verifies and applies it through an approved process.'],
 'Which parts of a GBP package require business-owner confirmation?',
 'Preparation can be automated. External publication remains controlled.'),
('Slice 7 — Local Schema and Citation Checker','2 minutes','Run the checker and show the JSON-LD preview. Point out supported properties and omitted unsupported properties.',
 ['Structured data gives search engines a machine-readable description of the business.','The system does not add fake ratings, reviews, address, phone, hours, prices, or coordinates. Unsupported properties are omitted.'],
 'Why is omitting an unknown property better than adding a placeholder?',
 'Structured data encodes verified facts; it does not manufacture authority.'),
('Slice 8 — AI Search Simulator and GEO Scorecard','2 minutes','Test questions about provider, location, services, same-day availability, and requesting a quote. Show evidence, missing information, suggested improvements, and readiness score.',
 ['The simulator checks whether current evidence supports common customer questions.','The score measures content and evidence readiness. It is not a Google ranking, traffic, lead, or revenue prediction.'],
 'Which missing answer would have the greatest effect on a customer’s decision?',
 'A readiness score guides improvement; it does not guarantee visibility.')]

for title, timing, action, says, question, point in slices:
    doc.add_heading(title, level=2)
    p=doc.add_paragraph(); r=p.add_run('Suggested time: '); r.bold=True; p.add_run(timing)
    label_box('DEMO ACTION', action, TEAL)
    for s in says: label_box('TEACHER SAYS', s, BLUE)
    label_box('ASK STUDENTS', question, GOLD)
    label_box('TEACHING POINT', point, NAVY)

# Real workflow
doc.add_heading('5. Demonstrate the Real Hermes Workflow', level=1)
doc.add_paragraph('Explain that the WordPress workspace teaches the workflow visually. Hermes can apply the same approach directly to a public website and a local source-code repository.')
label_box('TEACHER SAYS', 'A client can give us a public URL and a local project directory. Hermes can inspect the rendered website and the source code, produce a prioritized evidence-backed report, and identify the exact files that may need changes.', BLUE)
code_block('Audit this website for technical SEO, local SEO, and GEO readiness.\n\nWebsite URL: https://example.com\nLocal project directory: /path/to/project\nBusiness: A residential cleaning company serving San Jose\n\nPhase 1:\nInspect the public website and local source code. List prioritized improvements with evidence. Classify page decisions as UPDATE, CREATE, MERGE, or AVOID. Do not change files yet.\n\nPhase 2:\nAfter I approve the recommendations, implement only the approved changes locally. Do not publish or deploy. Run tests, start a local preview, and verify every changed page.')
label_box('TEACHER SAYS', 'After approval, Hermes can modify the local website, run tests, launch a preview, and verify the rendered result. Deployment remains a separate decision.', BLUE)

doc.add_heading('6. Before-and-After Example', level=1)
doc.add_heading('Before', level=2)
code_block('Title: Home\nHeading: Welcome to BrightClean\nContent: We provide quality cleaning.')
doc.add_paragraph('This gives search engines and AI systems very little information.')
doc.add_heading('Proposed Improvement', level=2)
code_block('Title: Residential and Move-Out Cleaning in San Jose | BrightClean\n\nHeading: Professional Cleaning Services for San Jose Homes\n\nContent: BrightClean provides residential and move-out cleaning services in San Jose. Customers can review available services and request a quote through the website.')
label_box('SAFETY NOTE', 'Use these statements only when the underlying business facts are confirmed.', RED)

# Closing
doc.add_heading('7. Closing Summary', level=1)
label_box('TEACHER SAYS', 'Today we used Hermes as a Local Visibility Agent. It checked what was true, mapped customer intent, reviewed service and location coverage, generated evidence-backed answers, prepared FAQs and structured data, and tested whether an AI system could understand the business.', BLUE)
label_box('TEACHER SAYS', 'The most important lesson is not that AI can write faster. The important lesson is that AI can operate a controlled business workflow.', BLUE)
code_block('Evidence before claims\nExisting pages before new pages\nReview before publishing\nTesting before deployment\nMeasurement before conclusions')
label_box('FINAL MESSAGE', 'A professional AI solo company does not merely generate content. It builds a repeatable system connecting business evidence, customer questions, website improvements, human review, and verified delivery.', NAVY)

# Exercise
doc.add_heading('8. Student Exercise', level=1)
doc.add_paragraph('Choose a real or fictional local service business: cleaning, landscaping, dental, tutoring, auto detailing, home repair, photography, or another local service.')
doc.add_heading('Required Deliverables', level=2)
number_list(['Business identity audit','Five local keyword and intent clusters','Existing-page inventory','UPDATE, CREATE, MERGE, or AVOID recommendations','Five customer questions for GEO','Evidence-backed answers where possible','Two questions the system must refuse to answer','Three FAQ drafts','Google Business Profile review checklist','Evidence-only LocalBusiness schema preview','Prioritized website improvement plan'])
doc.add_heading('Student Audit Prompt', level=2)
code_block('Act as a Local SEO and GEO Agent for this business.\n\nBusiness name:\nBusiness type:\nWebsite:\nTarget city:\nConfirmed services:\nConfirmed service areas:\nLocal source-code directory, if available:\n\n1. Audit the business identity and classify facts as confirmed, missing, inconsistent, or unverified.\n2. Create local keyword and customer-intent clusters.\n3. Check existing pages before recommending new pages.\n4. Classify recommendations as UPDATE, CREATE, MERGE, or AVOID.\n5. Test whether the website can answer common customer questions.\n6. Cite the evidence supporting every answer.\n7. Do not invent prices, reviews, ratings, locations, hours, phone numbers, or availability.\n8. Prepare FAQ, GBP, citation, and structured-data recommendations.\n9. Produce a prioritized implementation plan.\n10. Do not modify or publish anything until I approve the plan.')
doc.add_heading('Optional Implementation Prompt', level=2)
code_block('Implement only the approved critical and high-priority changes in the local website project.\n\n- Do not publish or deploy.\n- Preserve the existing visual design.\n- Do not invent business facts.\n- Make a Git checkpoint before editing.\n- Add or update tests where appropriate.\n- Run the complete build and test suite.\n- Start a local preview.\n- Verify every changed page in the browser.\n- Report files changed, tests run, and unresolved issues.')

# Timing table
doc.add_heading('9. Suggested Timing', level=1)
rows=[('Problem and concepts','2 min'),('Identity audit','2 min'),('Keywords and coverage','3 min'),('GEO supported and unsupported questions','3 min'),('FAQ and GBP preparation','3 min'),('Schema and AI Search Simulator','3 min'),('Hermes modification workflow','2 min'),('Summary','1 min'),('Total','19 min')]
t=doc.add_table(rows=1, cols=2); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.style='Table Grid'
set_cell_text(t.cell(0,0),'Segment',True,WHITE); set_cell_text(t.cell(0,1),'Time',True,WHITE); shade(t.cell(0,0),NAVY); shade(t.cell(0,1),NAVY)
for i,(a,b) in enumerate(rows,1):
    c=t.add_row().cells; set_cell_text(c[0],a,bold=(a=='Total')); set_cell_text(c[1],b,bold=(a=='Total'));
    if i%2==0: shade(c[0],LIGHT); shade(c[1],LIGHT)

# Footer/header and page numbers
for section in doc.sections:
    header=section.header.paragraphs[0]; header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=header.add_run('AI Solo Company  |  Class 5: Local SEO + GEO'); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(GRAY)
    footer=section.footer.paragraphs[0]; footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=footer.add_run('Classroom Demo Guide  •  Review-first and evidence-backed  •  Page '); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(GRAY)
    fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)

# Document properties
doc.core_properties.title='AI Solo Company Class 5 Demo Script — Local SEO + GEO'
doc.core_properties.subject='BrightClean classroom demo guide'
doc.core_properties.author='AI Solo Company'
doc.core_properties.keywords='AI Solo Company, Class 5, Local SEO, GEO, BrightClean, Hermes'

doc.save(OUT)
print(OUT)
