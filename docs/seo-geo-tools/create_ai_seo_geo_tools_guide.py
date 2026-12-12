from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

OUT=Path(__file__).with_name('AI-SEO-GEO-Tools-and-Software-Student-Guide.docx')
NAVY='12304A'; BLUE='247BA0'; TEAL='00A6A6'; GOLD='F2B134'; PALE='EAF6F6'; LIGHT='F4F7FA'; DARK='25313B'; GRAY='64748B'; WHITE='FFFFFF'

def shade(c,color):
    p=c._tc.get_or_add_tcPr(); e=p.find(qn('w:shd'))
    if e is None: e=OxmlElement('w:shd'); p.append(e)
    e.set(qn('w:fill'),color)
def margins(c,v=110):
    p=c._tc.get_or_add_tcPr(); m=p.first_child_found_in('w:tcMar')
    if m is None: m=OxmlElement('w:tcMar'); p.append(m)
    for n in ('top','start','bottom','end'):
        x=OxmlElement('w:'+n); x.set(qn('w:w'),str(v)); x.set(qn('w:type'),'dxa'); m.append(x)
def run(p,t,b=False,c=DARK,s=9,i=False,font='Aptos'):
    r=p.add_run(t); r.bold=b; r.italic=i; r.font.name=font; r.font.color.rgb=RGBColor.from_string(c); r.font.size=Pt(s); return r
def link(p,text,url):
    part=p.part; rid=part.relate_to(url,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
    h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid); r=OxmlElement('w:r'); pr=OxmlElement('w:rPr'); col=OxmlElement('w:color'); col.set(qn('w:val'),BLUE); pr.append(col); u=OxmlElement('w:u'); u.set(qn('w:val'),'single'); pr.append(u); r.append(pr); tx=OxmlElement('w:t'); tx.text=text; r.append(tx); h.append(r); p._p.append(h)
def callout(doc,title,text,color=TEAL):
    t=doc.add_table(rows=1,cols=1); t.alignment=WD_TABLE_ALIGNMENT.CENTER; c=t.cell(0,0); shade(c,PALE); margins(c,150); p=c.paragraphs[0]; run(p,title.upper()+'  ',True,color,9); run(p,text,False,DARK,9)

def tool(doc,n,name,kind,what,best,limit,url):
    p=doc.add_paragraph(style='ToolHeading'); run(p,f'{n:02d}  {name}',True,NAVY,13)
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(2); run(p,kind.upper(),True,TEAL,8)
    for a,b in [('What it does',what),('Best for',best),('Keep in mind',limit)]:
        p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(2); run(p,a+': ',True,DARK,9); run(p,b,False,DARK,9)
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(5); run(p,'Official site: ',True,DARK,8.5); link(p,url,url)

groups=[
('A. First-Party Measurement & Research',[
('Google Search Console','Measurement','Reports Google Search performance, indexing status, links, page experience signals, sitemaps, and URL inspection data.','Monitoring organic Google visibility and diagnosing crawling or indexing problems.','It covers Google Search, not every search engine, and does not replace conversion analytics.','https://search.google.com/search-console/about'),
('Google Analytics 4','Analytics','Measures website and app activity with event-based acquisition, engagement, conversion, and journey reports.','Connecting organic visits with on-site behavior and business outcomes.','It is not SEO-specific; consent, configuration, and attribution choices affect reported data.','https://marketingplatform.google.com/about/analytics/'),
('Google Keyword Planner','Keyword research','Finds keyword ideas and Google Ads-oriented demand forecasts.','Initial keyword discovery and paid-search planning.','Its data is designed for advertising; it is not an organic-ranking or SEO-difficulty score.','https://ads.google.com/home/tools/keyword-planner/'),
('Google Trends','Trend research','Shows relative interest in terms and topics over time, geography, category, and Google search surface.','Comparing seasonality, regional interest, and broad changes in demand.','Values are normalized samples, not absolute search volume.','https://trends.google.com/trends/'),
('Bing Webmaster Tools','Search diagnostics','Provides Bing performance reports, indexing tools, URL inspection, keyword research, backlinks, and sitemap submission.','Supplementing Google-focused data and diagnosing Microsoft search visibility.','Its reports apply to Microsoft’s search ecosystem.','https://www.bing.com/webmasters/about')]),
('B. All-in-One SEO Platforms',[
('Semrush','SEO suite','Combines keyword and competitor research, rank tracking, backlinks, site auditing, content workflows, and reporting.','Teams wanting a broad integrated SEO and competitive-intelligence platform.','Third-party traffic, keyword, and backlink figures are estimates, not first-party search-engine data.','https://www.semrush.com/'),
('Ahrefs','SEO suite','Provides backlink and competitor analysis, keyword research, rank tracking, content discovery, and technical auditing.','Link analysis, competitor research, and content opportunity discovery.','Database-derived metrics are estimates and do not replace Search Console or conversion data.','https://ahrefs.com/'),
('Moz Pro','SEO suite','Combines keyword research, campaign rank tracking, crawling, link research, page optimization, and reports.','Teams seeking a guided consolidated SEO workflow.','Proprietary metrics such as Domain Authority are comparative indicators, not Google ranking factors.','https://moz.com/products/pro')]),
('C. Technical SEO & Site Quality',[
('Screaming Frog SEO Spider','Technical crawler','Crawls websites to inspect metadata, directives, broken links, redirects, internal linking, and other technical/on-page elements.','Detailed audits, migrations, redirect checks, and large URL inventories.','It is a technical desktop tool; findings still require interpretation and prioritization.','https://www.screamingfrog.co.uk/seo-spider/'),
('Sitebulb','Technical crawler','Crawls and audits sites, explains and prioritizes issues, visualizes structure, and produces reports.','Technical audits that need stakeholder-friendly explanations.','Automated hints require context; not every warning is harmful or high priority.','https://sitebulb.com/'),
('PageSpeed Insights & Lighthouse','Performance testing','Combines available field data with Lighthouse lab diagnostics for performance, accessibility, best practices, and limited SEO checks.','Investigating Core Web Vitals and front-end performance improvements.','Lab and field data differ, scores vary, and Lighthouse is not a complete SEO audit.','https://pagespeed.web.dev/'),
('Google Rich Results Test','Structured data test','Checks whether a page or code sample may be eligible for Google-supported rich results and reports markup issues.','Testing supported structured data before deployment.','A valid test indicates technical eligibility, not guaranteed display.','https://search.google.com/test/rich-results'),
('Schema.org Validator','Structured data test','Validates Schema.org markup from a page or code snippet.','Checking vocabulary and syntax beyond Google-specific rich-result types.','Validation does not prove search eligibility or that the markup matches visible content.','https://validator.schema.org/')]),
('D. WordPress & Content Optimization',[
('WordPress','Content management','Open-source CMS for creating, editing, scheduling, publishing, and extending websites through themes, plugins, and APIs.','Editorial workflows and sites needing content ownership and extensibility.','SEO, security, accessibility, and speed depend on configuration, hosting, themes, and plugins.','https://wordpress.org/'),
('Yoast SEO','WordPress SEO','Adds metadata, XML sitemaps, schema output, social previews, and content/readability analysis in WordPress.','Foundational on-page and technical SEO controls inside WordPress.','Checklist scores cannot prove intent fit, factual quality, competitiveness, or ranking potential.','https://yoast.com/wordpress/plugins/seo/'),
('Rank Math','WordPress SEO','Provides metadata, schema, sitemaps, content analysis, redirects, and integrations in WordPress.','Users wanting extensive SEO configuration inside the CMS.','More options increase setup complexity; optimization scores are guidance, not ranking evidence.','https://rankmath.com/wordpress/plugin/seo-suite/'),
('Surfer SEO','AI content optimization','Analyzes search results and content patterns to create guidelines, briefs, scores, and AI-assisted optimization workflows.','Drafting or refreshing search-focused pages.','Correlation-based recommendations can cause over-optimization if followed mechanically.','https://surferseo.com/'),
('Clearscope','AI content optimization','Creates content briefs, relevant-term recommendations, grading, and editorial optimization guidance.','Editorial teams that need a consistent search-content briefing workflow.','Content grades do not capture every factor such as links, authority, originality, or conversion quality.','https://www.clearscope.io/'),
('MarketMuse','AI content strategy','Uses AI-assisted content inventory analysis, topic research, planning, briefs, and optimization.','Building topic clusters and prioritizing gaps across a larger content library.','Generated opportunities and model assessments must be validated against business goals and first-party data.','https://www.marketmuse.com/'),
('Frase','AI content workflow','Supports SERP research, outlines, briefs, optimization, and AI-assisted drafting.','Rapid preparation of search-oriented briefs and first drafts.','Generated text requires fact-checking, originality review, and brand/editorial judgment.','https://www.frase.io/')]),
('E. GEO / AI Search Visibility Platforms',[
('Profound','GEO · Hybrid','Analyzes brand appearance, citations, and competitive visibility in supported AI answer engines and connects findings to improvement workflows.','Enterprise teams and agencies needing large-scale AI visibility intelligence.','Measurements are based on supported engines and sampled prompts, not every user interaction.','https://www.profound.com/'),
('Scrunch AI','GEO · Hybrid','Monitors how AI agents represent a brand and helps identify content or website issues affecting AI interpretation.','Organizations focused on both AI brand representation and agent-readable web experiences.','It cannot control how third-party models generate answers.','https://scrunchai.com/'),
('Otterly.AI','GEO · Monitoring','Tracks brand mentions, linked and unlinked citations, and visibility for defined prompts across supported AI-search platforms.','Straightforward recurring AI-answer monitoring.','Tracked prompts are samples and do not represent all personalized or ad hoc queries.','https://otterly.ai/'),
('Peec AI','GEO · Monitoring','Tracks visibility, position, citations, sentiment, and competitors across supported AI search systems.','Prompt-level dashboards and competitive benchmarking.','Measurement does not itself optimize or publish content; results depend on configured prompts and markets.','https://peec.ai/'),
('Goodie AI','GEO · Hybrid','Combines AI-search visibility monitoring with insights and recommendations intended to improve discoverability.','Brands and agencies seeking monitoring plus optimization guidance.','Recommendations require validation and implementation; scores are not universal AI rankings.','https://www.goodie.ai/'),
('AthenaHQ','GEO · Hybrid','Provides AI-search visibility tracking and action-oriented workflows for improving brand presence in generative engines.','Growth and content teams connecting prompt intelligence to optimization work.','No tool can guarantee inclusion or placement in a third-party model’s answer.','https://www.athenahq.ai/'),
('Semrush AI Visibility Toolkit','GEO · Hybrid','Measures brand visibility in AI-generated answers, compares competitors, analyzes prompts/topics, and surfaces opportunities.','Existing Semrush teams adding AI visibility to established SEO workflows.','Its metrics depend on supported platforms, prompts, and methodology and differ from conventional rank tracking.','https://www.semrush.com/ai-visibility/'),
('Ahrefs Brand Radar','GEO · Monitoring','Searches Ahrefs datasets for brand mentions and visibility across AI answers and web-search surfaces.','SEO and PR research into brand share of voice, citations, and mentions.','It is mainly discovery and measurement, not an automated GEO optimization system.','https://ahrefs.com/brand-radar'),
('ZipTie.dev','GEO · Monitoring','Tracks AI-search brand presence and citations and highlights visibility gaps.','SEO teams wanting technically oriented AI-search monitoring.','Finding a gap does not guarantee that a content change will alter generated answers.','https://ziptie.dev/'),
('Writesonic GEO','GEO · Hybrid','Combines AI visibility tracking, citation/content analysis, competitive insights, and content optimization workflows.','Teams wanting creation, optimization, and monitoring in one platform.','Generated recommendations and content still need editorial and factual review.','https://writesonic.com/geo'),
('HubSpot AI Search Grader','GEO · Diagnostic','Provides a quick diagnostic of how a brand appears in supported AI-search results, including visibility/awareness and sentiment-style indicators.','Free baseline checks, classroom demonstrations, and early discovery.','It is a snapshot rather than complete continuous monitoring across every prompt, engine, or user.','https://www.hubspot.com/ai-search-grader')]),
('F. Local SEO, Questions, Data & Reporting',[
('Google Business Profile','Local SEO','Manages eligible business information on Google Search and Maps, including hours, photos, posts, reviews, and customer interactions.','Maintaining accurate local business details and monitoring local engagement.','Eligibility, verification, features, and display are controlled by Google.','https://www.google.com/business/'),
('BrightLocal','Local SEO platform','Offers local rank tracking, citation workflows, local audits, reputation management, and reporting.','Agencies or multi-location teams managing local visibility and reviews.','Coverage and tracked results vary by country, directory, location, settings, and plan.','https://www.brightlocal.com/'),
('Whitespark','Local SEO platform','Provides local rank tracking, citation research/building, review tools, and local-search services.','Citation opportunities, configured local result monitoring, and review workflows.','Submission does not guarantee listing acceptance, retention, or search outcomes.','https://whitespark.ca/'),
('AlsoAsked','Question research','Visualizes relationships among questions found in Google’s People Also Ask results.','Discovering customer questions, subtopics, FAQ candidates, and linking ideas.','Questions vary by query, location, language, device, and time and need subject-matter validation.','https://alsoasked.com/'),
('DataForSEO','SEO data API','Provides APIs and datasets for SERPs, keywords, backlinks, listings, on-page analysis, and related search data.','Internal software, automated reporting, and large-scale research pipelines.','It requires engineering and data-quality controls; results vary by endpoint, market, timing, and settings.','https://dataforseo.com/'),
('Looker Studio','Reporting','Builds shareable dashboards from supported data connectors with filters, calculated fields, and visualizations.','Combining search, analytics, advertising, spreadsheet, and business data into reports.','Report quality depends on source quality and connector configuration; complex reports can face freshness or quota limits.','https://lookerstudio.google.com/')])]

doc=Document(); sec=doc.sections[0]; sec.top_margin=Inches(.65); sec.bottom_margin=Inches(.65); sec.left_margin=Inches(.75); sec.right_margin=Inches(.75)
doc.styles['Normal'].font.name='Aptos'; doc.styles['Normal'].font.size=Pt(9.2); doc.styles['Normal'].font.color.rgb=RGBColor.from_string(DARK)
for n,size,c in [('Title',31,NAVY),('Heading 1',20,NAVY),('Heading 2',15,TEAL),('Heading 3',11,DARK)]:
    s=doc.styles[n]; s.font.name='Aptos Display'; s.font.size=Pt(size); s.font.bold=True; s.font.color.rgb=RGBColor.from_string(c)
s=doc.styles.add_style('ToolHeading',WD_STYLE_TYPE.PARAGRAPH); s.font.name='Aptos Display'; s.font.bold=True; s.font.size=Pt(13); s.font.color.rgb=RGBColor.from_string(NAVY); s.paragraph_format.space_before=Pt(9); s.paragraph_format.space_after=Pt(1); s.paragraph_format.keep_with_next=True
h=sec.header.paragraphs[0]; h.alignment=WD_ALIGN_PARAGRAPH.RIGHT; run(h,'AI SOLO COMPANY  •  SOFTWARE FIELD GUIDE',True,TEAL,8)
f=sec.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER; run(f,'AI SEO + GEO Tools  |  Student edition  •  ',False,GRAY,8); fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); f._p.append(fld)
# cover
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(60); run(p,'AI SEO + GEO',True,NAVY,34)
p=doc.add_paragraph(); run(p,'Tools & Software Guide',True,TEAL,27)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(10); run(p,'What each platform does • Best use • Limitations • Official links',False,DARK,13)
t=doc.add_table(rows=1,cols=1); c=t.cell(0,0); shade(c,NAVY); margins(c,220); p=c.paragraphs[0]; run(p,'STUDENT REFERENCE\n',True,WHITE,12); run(p,'Traditional SEO • Technical SEO • Local SEO • GEO / AI Search Visibility',False,WHITE,10)
doc.add_paragraph(); callout(doc,'Important','No tool guarantees rankings, citations, AI mentions, traffic, leads, or revenue. Use software as evidence and workflow support—not as an automatic decision-maker.',GOLD)
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(70); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; run(p,'AI Solo Company classroom edition',False,GRAY,10)
doc.add_page_break()
# orientation
doc.add_heading('1. How to Use This Guide',1)
doc.add_paragraph('This guide groups widely used SEO and GEO software by job. Start with the business question, then choose the smallest tool that can provide the needed evidence. Product features, supported AI engines, quotas, geographic coverage, and pricing can change; always confirm current details on the linked official website.')
callout(doc,'SEO vs. GEO','SEO supports discovery and performance in conventional search. GEO (Generative Engine Optimization) improves how clearly verified information can be retrieved, understood, cited, and summarized by AI answer systems. GEO visibility is variable and cannot be guaranteed.',TEAL)
doc.add_heading('2. A Practical Tool Stack',1)
stack=[('Measure','Search Console + GA4 + Bing Webmaster Tools'),('Research','Keyword Planner / Google Trends + Semrush, Ahrefs, or Moz'),('Audit','Screaming Frog or Sitebulb + PageSpeed Insights'),('Create','WordPress + one content workflow tool'),('Validate','Rich Results Test + Schema.org Validator + human review'),('Local','Google Business Profile + BrightLocal or Whitespark'),('GEO monitor','Choose one monitoring platform and define a stable prompt set'),('Report','Looker Studio or the suite’s reporting layer')]
t=doc.add_table(rows=1,cols=2); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,x in enumerate(('Need','Example tools')): shade(t.cell(0,i),NAVY); margins(t.cell(0,i)); run(t.cell(0,i).paragraphs[0],x,True,WHITE,9)
for a,b in stack:
    c=t.add_row().cells; margins(c[0]); margins(c[1]); run(c[0].paragraphs[0],a,True,TEAL,9); run(c[1].paragraphs[0],b,False,DARK,9)
doc.add_heading('3. Before You Buy Software',1)
for x in ['Define the decision the tool must support.','Confirm the countries, languages, devices, search engines, and AI answer engines covered.','Ask whether metrics are first-party observations, vendor estimates, or model-generated recommendations.','Test with your own pages, queries, prompts, and conversion definitions.','Check export/API access, data retention, privacy, team permissions, and WordPress/CMS compatibility.','Avoid paying for duplicate features across multiple all-in-one platforms.','Keep content, listing changes, and publication review-first.']:
    doc.add_paragraph('☐  '+x)
# tools
count=0
for title,items in groups:
    doc.add_page_break(); doc.add_heading(title,1)
    for item in items:
        count+=1; tool(doc,count,*item)
# compare section
doc.add_page_break(); doc.add_heading('4. Choosing a GEO Monitoring Tool',1)
doc.add_paragraph('GEO platforms differ mainly in engine coverage, prompt design, refresh frequency, citation capture, geography, competitive analysis, workflow integrations, and reporting. Ask vendors to demonstrate the same prompt set before comparing results.')
t=doc.add_table(rows=1,cols=2); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
for i,x in enumerate(('Evaluation question','Why it matters')): shade(t.cell(0,i),NAVY); margins(t.cell(0,i)); run(t.cell(0,i).paragraphs[0],x,True,WHITE,9)
qs=[('Which AI engines are supported?','Coverage changes and may not include every product, model, or mode.'),('Can we control prompts, location, and language?','Visibility depends strongly on the exact question and context.'),('Are citations and linked sources captured?','Mentions, citations, links, and sentiment are different signals.'),('How often are prompts rerun?','AI answers vary over time; a single snapshot is weak evidence.'),('Can data be exported or accessed by API?','You may need reproducible analysis and reporting outside the platform.'),('How are visibility scores calculated?','Vendor scores are not universal rankings; methodology determines meaning.'),('Does it recommend actions or only monitor?','Monitoring identifies gaps; optimization and publishing usually happen elsewhere.'),('Can it separate brands, products, topics, and competitors?','Entity ambiguity can distort conclusions.')]
for a,b in qs:
    c=t.add_row().cells; margins(c[0]); margins(c[1]); run(c[0].paragraphs[0],a,True,TEAL,8.7); run(c[1].paragraphs[0],b,False,DARK,8.7)

doc.add_heading('5. Suggested Student Exercises',1)
for a,b in [('SEO evidence lab','Compare one page in Search Console, a crawler, and PageSpeed Insights. Explain what each tool can and cannot prove.'),('Keyword lab','Compare Keyword Planner, Google Trends, and one SEO suite. Label first-party data, estimates, and hypotheses.'),('Content lab','Create one brief in an AI content tool, then fact-check every commercial claim against an evidence registry.'),('Local SEO lab','Audit a fictional Google Business Profile and citation worksheet. Do not modify a real listing.'),('GEO baseline lab','Choose five stable customer questions, run a diagnostic or monitoring tool, and record mentions, citations, missing facts, and variability.'),('Tool selection memo','Recommend a minimum tool stack for a small business and justify every subscription by the decision it supports.')]:
    p=doc.add_paragraph(style='Heading 3'); run(p,a,True,TEAL,10); run(p,' — '+b,False,DARK,10)

doc.add_heading('6. Final Safety Checklist',1)
for x in ['Do not treat third-party estimates as first-party facts.','Do not interpret a content score as a ranking prediction.','Do not represent a sampled AI prompt result as universal visibility.','Do not publish AI-generated commercial claims without evidence and human review.','Do not add schema that conflicts with visible page content.','Do not create unsupported city pages, reviews, ratings, prices, locations, or credentials.','Do not make external listing or WordPress publication changes without approval.','Record the tool, settings, location, language, date, and limitations for reproducible work.']:
    doc.add_paragraph('☐  '+x)

props=doc.core_properties; props.title='AI SEO + GEO Tools and Software Student Guide'; props.subject='Reference guide to traditional SEO, local SEO, and GEO software'; props.author='AI Solo Company'; props.keywords='SEO, GEO, AI search, software, local SEO, student guide'
doc.save(OUT)
check=Document(OUT); assert len(check.paragraphs)>200 and len(check.tables)>=5 and count>=35
assert any('AI SEO + GEO' in p.text for p in check.paragraphs)
print(f'Created {OUT} | tools={count} paragraphs={len(check.paragraphs)} tables={len(check.tables)}')
