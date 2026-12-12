# Class 4 — Existing AI Solo Company SEO Console Demo Assessment

Reviewed: 2026-11-29

## Executive recommendation

Reuse the existing **SEO Content Agent Studio** for Class 4 rather than building a new SEO interface immediately. Use a focused subset of the existing workflow and relabel it in the lesson as the **Class 4 AI SEO Workflow**.

Recommended live-demo path:

1. Single-page SEO audit
2. BrightClean business brief
3. Keyword research and search-intent review
4. Five suggested content angles
5. Selected SEO brief
6. Full article generation
7. WordPress HTML preview
8. WordPress Draft creation

Keep the content-cluster publish queue and CRM feedback loop as optional advanced material rather than part of the core live demonstration.

## Existing features confirmed in the console

### 1. Business and project intake

The form already captures:

- Target website URL
- Business/brand
- Core offer
- Audience
- Region/market
- Primary goal
- Content type: blog, service page, location page, or guide
- Research source mode
- Language
- Topic/problem
- Proof points and constraints
- Freeform article guidance

This is sufficient for the Class 4 **Business Brief** step.

### 2. Website-aware keyword research

The console can fetch the target site and display:

- Number of analyzed pages
- Page titles and visible site signals
- Ranked keyword opportunities
- Search intent
- Funnel stage
- Suggested page type
- Priority score
- Research source/mode

The live browser review successfully analyzed four pages from the loaded EasiioDev demonstration and generated eight opportunities.

### 3. Content-angle generation

The UI generates five content ideas and shows:

- Proposed title/angle
- Primary keyword
- Content/page type
- Intent
- Business rationale

This can serve as the Class 4 **keyword-to-page decision discussion**, but it currently does not explicitly label decisions as CREATE / UPDATE / MERGE / AVOID.

### 4. Selected SEO brief

The selected-brief view includes:

- Primary keyword
- Slug
- CTA
- Intent
- Recommended outline
- Top page titles/signals
- FAQ prompts

The lower output panel also supports a complete brief packet with title, slug, meta description, outline, FAQ, internal links, and CTA.

### 5. Full article writer

The console includes:

- Generate full article
- Copy article
- Saved review artifact
- Visible article output
- Human quality-gate language

This is usable for showing **brief before draft**.

### 6. WordPress-safe handoff

The console includes:

- Rendered WordPress HTML preview
- Raw HTML source preview
- Draft title, slug, excerpt, body, and SEO fields
- Teacher/editor review notes
- Post versus page selection
- Create WordPress Draft
- Retry draft push
- Open draft link
- Draft history
- Local-package fallback when remote WordPress is not configured

This strongly matches the Class 4 requirement: **review before publishing**. The interface does not need a publish action for the class.

### 7. Saved workspaces and queue

The system supports:

- Saved managed sites
- Saved business briefs
- Reopening prior work
- Content-cluster queue
- Item stages such as briefed, drafted, previewed, and sent to WordPress draft

This is valuable for homework and later operational teaching, but the queue is too much for the main live demo.

### 8. CRM/traffic feedback loop

The console can:

- Load visitor/lead feedback by site ID
- Recommend content actions
- Regenerate a brief from feedback
- Show a before-versus-after diff
- Save accepted teaching examples

Use this as the closing “SEO is a learning loop” demonstration or as homework. It is not a substitute for real GSC data.

### 9. Single-page SEO audit

The console can fetch one page server-side and report:

- Page title
- Heading structure
- Link profile
- Image-alt coverage
- Structured issues
- Severity and suggested fixes
- Saved audit artifact

This should be the opening Class 4 SEO activity because students can see a concrete problem before generating anything.

## What worked in verification

Existing test scripts passed for:

- WordPress draft package and authenticated endpoints
- WordPress retry flow
- CRM/traffic feedback
- Single-page audit
- Brief ideas and keyword-research endpoint
- Content-cluster queue
- Core SEO Content Agent static UI
- Student workspace integration

A temporary isolated gateway was used for visual review without changing the live website or credentials. The console loaded, accepted the built-in demo, fetched the target site, and rendered keyword opportunities, KPIs, five content ideas, and a selected brief.

## Problems found

### High priority — research labels can look like real measured data

The fallback output displayed:

- Numeric priority scores
- Difficulty labels such as low/high
- Source `site-content+heuristic`

For Class 4, explicitly explain that these are **heuristic classroom estimates**, not measured search volume or provider-backed keyword difficulty. Prefer a visible banner:

> Classroom hypothesis — no verified keyword-volume or difficulty data is connected.

Do not teach the priority numbers as market facts.

### High priority — generated keyword phrases are unnaturally long

The generated demo appended the full market phrase to long topics, producing strings such as a topic plus “United States and global English-speaking markets.” These are useful as planning seeds but not polished target keywords.

Before class, use a narrow BrightClean input:

- Region: `San Jose, California`
- Topic: `move-out cleaning`
- Content type: `service page`

The instructor should manually select or edit the clean target phrase:

`move out cleaning san jose`

### High priority — saved workspace failed in isolated review

Keyword research rendered successfully, but the final status was:

`Could not save the Class 8 site workspace.`

This occurred in the temporary review gateway and needs a pre-class live-admin check. The core research output still rendered. Do not depend on saved-workspace persistence during the live demo until verified in the production admin session.

### Medium priority — missing explicit cannibalization decision

The console analyzes existing pages but does not visibly force:

- CREATE
- UPDATE
- MERGE
- AVOID

The teacher should add this decision verbally or in a prepared worksheet. This is an important Class 4 concept.

### Medium priority — evidence registry is implicit

The form has proof points and constraints, but commercial claims are not displayed as a formal verified/needs-verification/prohibited registry.

For BrightClean, prepare a five-row evidence table before generating the draft. Do not rely on the model to distinguish approved facts automatically.

### Medium priority — QA gate is incomplete as a dedicated stage

The article writer uses review-safe language, but the interface does not expose one consolidated PASS / NEEDS REVIEW / BLOCK SEO QA result covering:

- Intent fit
- Cannibalization
- Unsupported claims
- Metadata
- Internal links
- Image metadata
- CTA accuracy
- Publication state

Use a teacher QA checklist for Class 4, or add this explicit gate later.

### Engineering/test drift

Two repository checks currently fail:

1. `class8_phaseg_keyword_research_test.py` expects a DataForSEO backend helper that is absent from the checked-in gateway.
2. `class8_phasei_article_writer_test.py` expects an exact article-success message that has drifted from the current JavaScript.

This does not invalidate all console features, but it means the full suite is not green. Resolve or re-baseline these before calling the complete Class 4 workflow production-ready.

## Recommended 30-minute live demo

### Part 1 — Audit the existing BrightClean page (5 minutes)

- Open Phase F single-page audit.
- Paste the BrightClean page URL.
- Review title, H1s, links, and image-alt coverage.
- Ask students: create a new page, or improve an existing page?

### Part 2 — Load the BrightClean business brief (3 minutes)

Use:

- Business: BrightClean San Jose
- Offer: move-out and deep-cleaning inquiry service
- Audience: renters, homeowners, and property managers preparing a move
- Region: San Jose, California
- Goal: qualified cleaning inquiries
- Content type: service page
- Topic: move-out cleaning
- Research mode: local heuristic unless a live provider is verified

Proof/constraints:

- Use only approved BrightClean service facts.
- Demo/example pricing must be labeled.
- Do not claim guaranteed availability.
- An inquiry is not a confirmed booking.

### Part 3 — Generate and review keyword opportunities (5 minutes)

Teach students to inspect:

- Search intent
- Funnel stage
- Page type
- Existing-page overlap
- Source mode

Manually choose:

`move out cleaning san jose`

Label fallback metrics as hypotheses.

### Part 4 — Review five ideas and select one brief (4 minutes)

Choose the service-page angle. State the page-map decision explicitly:

`CREATE`, `UPDATE`, `MERGE`, or `AVOID`.

### Part 5 — Review the selected brief (4 minutes)

Check:

- Title/H1
- Slug
- Intent
- Outline
- FAQ
- Internal links
- CTA
- Evidence and prohibited claims

### Part 6 — Generate the article/page draft (4 minutes)

Show that generation happens only after the brief is approved. Plant one unsupported sentence and ask students to find it.

### Part 7 — Preview WordPress HTML and create Draft (4 minutes)

- Review rendered HTML.
- Review raw source.
- Add teacher notes.
- Select Page-style draft.
- Create Draft only.
- Show draft history or local-package fallback.

### Part 8 — Close the loop (1 minute)

Show the CRM feedback panel and explain that future decisions should use traffic, inquiry, and eventually GSC evidence rather than assumptions.

## Use now versus postpone

### Use in the core Class 4 demo

- Single-page audit
- Business intake
- Website-aware keyword opportunities
- Search intent
- Five content ideas
- Selected content brief
- Full article generation
- WordPress HTML preview
- Draft-only WordPress handoff

### Use as optional closing material

- Saved site workspace
- Content-cluster queue
- CRM/traffic feedback
- Saved teaching examples

### Postpone or fix before relying on it

- Provider-backed keyword metrics unless DataForSEO is verified
- Exact keyword difficulty claims
- Automatic saved-workspace persistence
- Full content queue walkthrough
- Direct remote WordPress draft creation unless the destination is tested before class
- Any publishing action

## Screenshots

- Initial SEO console: `/home/jianl/.hermes/tmp/class4-seo-console-review/seo-console-initial.png`
- Generated keyword dashboard: `/home/jianl/.hermes/tmp/class4-seo-console-review/seo-console-generated.png`
