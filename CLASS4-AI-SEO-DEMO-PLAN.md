# Class 4 Main Demo Plan — BrightClean AI SEO Autopilot

## Recommendation

After the Image Recognition and WebMCP carryover demos, run one integrated **AI SEO Autopilot** demonstration:

> Turn the classroom keyword **“move out cleaning san jose”** into an evidence-grounded, review-ready service-page draft—without inventing keyword metrics, duplicating an existing page, or automatically publishing it.

This is the main Class 4 demo. Vision and WebMCP are inputs to it rather than unrelated demonstrations.

## Student-visible outcome

By the end, students see seven tangible artifacts:

1. Business/evidence packet
2. Keyword and intent card
3. Keyword-to-page decision
4. Content brief
5. Grounded page draft
6. SEO QA report
7. WordPress Draft preview or draft record

## Three rules displayed throughout

1. **Intent Before Content**
2. **Evidence Before Generation**
3. **Review Before Publishing**

## Recommended duration

**35–45 minutes**, after the 15–20 minute Vision/WebMCP carryover segment.

| Stage | Time | Teacher action | Student lesson |
|---|---:|---|---|
| 1. Define the query | 3 min | Enter `move out cleaning san jose` | A keyword represents a user task |
| 2. Retrieve evidence | 5 min | Call BrightClean WebMCP tools | Commercial claims need approved facts |
| 3. Classify intent | 4 min | Label local commercial/transactional intent | Intent determines page type |
| 4. Map keyword to page | 5 min | Compare existing pages; choose create/update/merge/avoid | Check cannibalization before writing |
| 5. Build brief | 6 min | Produce outline, evidence, questions, links, CTA, prohibited claims | A brief is a control layer |
| 6. Add image SEO | 4 min | Reuse approved Vision output for alt text/caption | Vision output needs human approval |
| 7. Generate draft | 6 min | Create one grounded sample page | AI may phrase facts, not invent them |
| 8. Run QA gate | 5 min | Return PASS / NEEDS REVIEW / BLOCK | QA can stop publication |
| 9. Draft handoff | 4 min | Show diff and create WordPress Draft only | Publishing is a separate decision |
| 10. Measurement loop | 3 min | Define GSC + GA4/CRM measures | SEO is an optimization loop |

## Demo narrative

### Stage 1 — User task and search intent

**Input:** `move out cleaning san jose`

Expected classification:

- Region: San Jose
- Intent: local commercial / transactional
- Funnel stage: consideration-to-action
- Recommended page type: service landing page
- Classroom status: keyword hypothesis unless live provider data is connected

Do not display fabricated search volume, keyword difficulty, CPC, or ranking predictions.

### Stage 2 — Evidence retrieval through WebMCP

Use the existing bounded BrightClean tools:

- `get_service_catalog`
- `check_service_area` with `95112`
- `get_service_policy`

Create an evidence table:

| Claim | Evidence source | Approved use |
|---|---|---|
| BrightClean is a fictional San Jose classroom business | fixed site identity | Page context |
| Deep-cleaning demo rate | service catalog | May appear only with “demo/example” wording |
| ZIP 95112 is in the demonstration area | service-area tool | Must not imply availability |
| Inquiry is not a confirmed booking | service policy | CTA disclosure |

Anything absent from the evidence packet—licenses, guarantees, real testimonials, same-day availability, exact completion time—must be blocked.

### Stage 3 — Keyword-to-page map

Show the four decisions:

- **Create:** no suitable existing page
- **Update:** an existing page matches the same task
- **Merge:** multiple weak pages compete
- **Avoid:** query is irrelevant, unsupported, or would create cannibalization

For the classroom demo, choose **Create a draft service page** only after showing that the current homepage/deep-cleaning card does not fully satisfy the move-out task.

Proposed URL:

`/move-out-cleaning-san-jose/`

### Stage 4 — Content brief

Generate a structured brief containing:

- Primary query and intent
- Audience task
- Proposed title and slug
- Page goal
- H1 and section outline
- Real user questions
- Approved evidence IDs
- Internal-link targets
- Image and alt-text requirement
- CTA
- Prohibited claims

Suggested outline:

1. Move-out cleaning help for San Jose transitions
2. What the service can cover
3. How to prepare the empty home
4. Demo pricing explanation and scope caveat
5. San Jose demonstration service-area check
6. Frequently asked questions
7. Request an inquiry—not a guaranteed booking

### Stage 5 — Image SEO

Use one privacy-safe room image in the Image Recognition panel. After human review, produce:

- Filename candidate: `move-out-cleaning-san-jose-empty-living-room.jpg`
- Alt-text candidate describing only visible content
- Caption candidate
- Service-page mapping
- Review flag if the image contains people, addresses, documents, reflections, or uncertain conditions

Do not use Vision output to infer hazards, cleanliness severity, price, duration, or protected attributes.

### Stage 6 — Grounded draft

Generate only one page sample. Require each commercial statement to map to the evidence packet.

The draft must:

- Answer the move-out task quickly
- Use the keyword naturally
- Include San Jose context without location stuffing
- Separate example/demo pricing from a quote
- Avoid guaranteed availability or ranking claims
- Include useful preparation guidance
- Link to related services and service-area information
- End with an inquiry CTA

### Stage 7 — SEO QA gate

Return one status:

- **PASS:** review-ready
- **NEEDS REVIEW:** usable after named corrections
- **BLOCK:** unsafe, unsupported, duplicated, or technically invalid

Checks:

- Intent/page-type match
- Existing-page cannibalization
- Unsupported claims
- Title, H1, slug, and meta description
- Natural keyword use
- Semantic coverage and user questions
- Internal links
- Image filename/alt/caption
- CTA accuracy
- Canonical/indexability assumptions
- Draft—not published—state

Plant one deliberate error for teaching, such as “Book guaranteed same-day service,” and show the QA gate blocking it.

### Stage 8 — WordPress Draft handoff

Before writing, show:

- Destination site
- Proposed URL
- New page versus update decision
- Content and SEO-field preview
- Evidence/QA status
- Draft status

Create a **Draft only** after instructor approval. Never publish automatically during the lesson.

If WordPress is unavailable, use a realistic local handoff payload and screenshot labeled “simulation”; do not pretend it was created remotely.

### Stage 9 — Feedback loop

Define measurements without promising rankings:

**Google Search Console**

- Impressions for the target query cluster
- Click-through rate
- Average position, interpreted cautiously

**GA4 or CRM**

- Service-page CTA clicks
- Valid inquiry submissions
- Inquiry-to-qualified-lead rate

Two-week decision examples:

- High impressions + low CTR → test title/meta
- Position 8–20 + good engagement → improve evidence and internal links
- Traffic + weak conversion → improve page/CTA alignment
- No signal → inspect indexability, intent, evidence, and whether creating the page was justified

## Suggested UI: “SEO Autopilot Studio”

Add a third classroom surface beneath the current AI Demo Lab, or create `/seo-studio.html`.

### Left rail — workflow

1. Evidence
2. Keyword
3. Page Map
4. Brief
5. Draft
6. QA
7. Handoff
8. Measure

### Main panel

- Current artifact rendered as readable cards/table
- Evidence citations visible beside claims
- Editable human-review fields
- Deliberate-error toggle for the QA demonstration

### Right rail — control state

- Source status
- Confidence/data status
- Human approval status
- Side-effect level
- Current gate: PASS / NEEDS REVIEW / BLOCK

### Important controls

- `Retrieve BrightClean facts`
- `Classify intent`
- `Check existing pages`
- `Build content brief`
- `Add approved image metadata`
- `Generate grounded sample`
- `Run SEO QA`
- `Preview WordPress draft`
- `Confirm draft creation`

Do not provide a `Publish` button in the classroom demo.

## Instructor setup checklist

- [ ] BrightClean services are running
- [ ] A privacy-safe image is available locally
- [ ] WebMCP read-only calls work
- [ ] Existing-page inventory is available
- [ ] Evidence packet contains only approved BrightClean facts
- [ ] Keyword metrics are blank or clearly labeled as hypotheses
- [ ] A deliberate unsupported claim is prepared for QA blocking
- [ ] WordPress destination is available, or simulation mode is clearly labeled
- [ ] Backup screenshots exist for each stage
- [ ] No secrets appear in slides, browser tools, terminal history, or artifacts

## Student exercise after the demo

Give each student one query variant, such as:

- `apartment move out cleaning san jose`
- `deep cleaning san jose`
- `recurring house cleaning san jose`

They must submit:

1. Intent classification
2. Create/update/merge/avoid decision
3. Five-row evidence registry
4. One-page content brief
5. Human-approved image metadata
6. Draft excerpt
7. QA result
8. WordPress Draft screenshot or labeled simulation
9. Three GSC measures and one conversion measure

## Success criteria

The demonstration succeeds when students can explain:

- why the page type follows intent;
- why existing pages are checked before generation;
- which claims are supported by evidence;
- why Vision output needs review;
- why QA can block a draft;
- why WordPress receives a draft rather than an automatic publication;
- how performance data feeds the next improvement cycle.
