# AI SEO Skills Review and Gap Analysis

## Executive summary

The current Hermes skill library already covers several important SEO tasks, but it is not yet organized as one modular, end-to-end AI SEO operating system.

Existing strengths:

- Static HTML page inspection and basic on-page/technical fixes
- Basic classroom keyword expansion and intent identification
- SEO/GEO planning, clusters, page plans, briefs, schema, and internal-link suggestions
- Website SEO copy packages
- Review-only WordPress/SEO Workspace draft creation
- Bulk Excel content generation
- Class 4 curriculum guidance and safety principles

Main gaps:

1. No platform-neutral single-page SEO inspector for both a live URL and local HTML.
2. No rigorous keyword research workflow that separates discovered evidence from hypotheses.
3. No explicit search-intent and SERP-pattern analyzer.
4. No site inventory plus keyword-to-page mapper with CREATE / UPDATE / MERGE / AVOID decisions.
5. No claim-level business evidence registry used by downstream drafting and QA.
6. No dedicated content-brief builder with required evidence and prohibited claims.
7. No deterministic SEO QA gate that returns PASS / NEEDS REVIEW / BLOCK.
8. No focused internal-link and cannibalization analysis skill.
9. No technical crawl/indexability skill for multi-page sites.
10. No GSC/GA4/CRM feedback-analysis skill for deciding what to update next.
11. No top-level AI SEO orchestrator that routes tasks through the right skills and preserves review-before-publish controls.

Recommendation: keep the existing skills, strengthen a few, and add a small family of focused Class 4 AI SEO skills rather than one oversized skill.

---

## 1. Existing skills reviewed

### A. `web-development/static-website-seo-audit`

**What it already does well**

- Inspects local/static HTML.
- Checks title, description, canonical, headings, social metadata, JSON-LD, image alt text, robots.txt, and sitemap.xml.
- Includes deterministic extraction before LLM interpretation.
- Can apply targeted fixes and verify pages over HTTP.

**Limitations**

- Primarily designed for static sites and local files, not a platform-neutral live URL.
- Focuses on structural presence more than search intent, evidence, content usefulness, duplication, or page-to-keyword fit.
- Some guidance is too template-oriented; schema types should be selected only when supported by visible page content.
- Does not produce a normalized machine-readable audit packet for reuse by other skills.

**Decision**: retain and extend, or make it a platform-specific implementation called by a new general page-inspection skill.

### B. `class8/keyword-research-skill`

**What it already does well**

- Simple student-friendly workflow.
- Expands seed keywords, identifies a primary keyword, supporting terms, intent, and a content angle.
- Correctly requires hypothesis labeling when no verified provider is connected.

**Limitations**

- Too lightweight for professional use.
- No clustering method, deduplication, localization, source capture, confidence, funnel stage, entity/question coverage, or page mapping.
- No explicit distinction among GSC evidence, provider metrics, autocomplete/related-query observations, site evidence, and model-generated hypotheses.

**Decision**: retain as the beginner/student version; add a professional keyword-research workbench skill.

### C. `marketing/seo-geo-growth`

**What it already does well**

- Produces keyword clusters, intent, buyer questions, page plans, schema, internal links, technical tasks, and blog briefs.
- Separates publishing from planning.

**Limitations**

- Broad and output-oriented rather than evidence-oriented.
- Combines traditional SEO and GEO, while Class 4 should keep detailed GEO for Class 5.
- Does not require an existing-page inventory or explicit cannibalization decision before recommending new pages.
- Does not define source/confidence fields or prohibit invented metrics in enough detail.

**Decision**: retain for marketing strategy and Class 5; do not use it as the sole Class 4 operational skill.

### D. `web-development/website-seo-content`

**What it already does well**

- Produces page goals, target keywords, title, description, headings, copy, CTA, FAQ, internal links, and schema suggestions.
- Supports multilingual content.

**Limitations**

- Starts too close to writing; it assumes keyword and page decisions are already sound.
- No claim-level evidence requirement.
- No explicit existing-page overlap or cannibalization check.
- No formal QA/blocking status.

**Decision**: retain as the writing layer, but place it after page mapping and content-brief approval.

### E. `web-development/seo-optimize`

**What it already does well**

- Provides a concise command workflow that delegates to `website-seo-content`.
- Covers metadata, headings, FAQ, schema, alt text, links, and QA.

**Limitations**

- It is a thin wrapper, not a complete audit or decision workflow.
- It can encourage direct optimization before evidence and mapping have been completed.

**Decision**: retain as a convenience command, but update it later to invoke inspection, page mapping, and QA when appropriate.

### F. `marketing/seo-workspace-blog-draft`

**What it already does well**

- Strong review-only draft workflow.
- Handles source research, internal-link discovery, optimistic versions, HTML compatibility, SEO checks, read-back verification, and publication boundaries.
- Does not confuse local revisions with WordPress drafts or published posts.

**Limitations**

- Focused on the final draft/handoff stage.
- Does not perform the earlier keyword, page-map, evidence-registry, and cannibalization decisions.

**Decision**: retain as the downstream WordPress/SEO Workspace handoff skill.

### G. `marketing/seo-keyword-content-excel`

**What it already does well**

- Robust workbook inspection, sample-first generation, checkpoint/resume, multilingual handling, deduplication, and safety controls.
- Suitable for bulk review-ready FAQ/content production.

**Limitations**

- It is a production utility, not keyword research.
- It should not decide which pages should exist or what keyword deserves a page.
- Bulk generation can amplify a weak page map if run too early.

**Decision**: retain after approved research, clustering, and mapping—not as the SEO system itself.

### H. `class4/class4-ai-seo-curriculum-builder`

**What it already does well**

- Defines the correct end-to-end teaching model:
  business facts → evidence → research → intent → page map → brief → grounded draft → QA → WordPress Draft → measurement.
- Includes modern SEO safeguards and the CREATE / UPDATE / MERGE / AVOID decision.
- Correctly prohibits fabricated keyword metrics, unsupported claims, and automatic publishing.

**Limitations**

- It is a curriculum/planning skill, not an executable task skill.
- Several tools it recommends do not yet exist as independent reusable skills.

**Decision**: use it as the architecture and teaching standard for the new skill family.

---

## 2. Coverage matrix

| Common AI SEO task | Current coverage | Assessment |
|---|---|---|
| Inspect one static HTML page | `static-website-seo-audit` | Strong for static HTML |
| Inspect one arbitrary live URL | Partial | Missing normalized, platform-neutral workflow |
| Check metadata/headings/images/schema | Existing | Good baseline |
| Evaluate intent-to-page fit | Partial | Needs dedicated criteria |
| Keyword expansion | `keyword-research-skill` | Basic/classroom level |
| Verified keyword metrics | Conditional/provider-dependent | Must never be invented |
| Keyword clustering | `seo-geo-growth` | Broad, insufficiently evidence-tracked |
| Search-intent classification | Existing in several skills | Needs one consistent taxonomy/confidence model |
| SERP pattern analysis | Missing | New skill needed |
| Existing-page inventory | Partial in console | No reusable standalone skill |
| Keyword-to-page mapping | Curriculum concept only | New skill needed |
| Cannibalization detection | Partial/advisory | New focused skill needed |
| CREATE / UPDATE / MERGE / AVOID | Curriculum only | New skill needed |
| Evidence registry | Curriculum only | New skill needed |
| Content brief | Existing broadly | Needs evidence-grounded dedicated skill |
| SEO content writing | `website-seo-content` | Good downstream layer |
| Bulk Excel generation | `seo-keyword-content-excel` | Strong utility |
| Image SEO | Partial | Could be a small dedicated or shared skill |
| Internal-link planning | Partial | Needs inventory-based workflow |
| Technical crawl/indexability | Partial for static sites | Multi-page/live-site skill missing |
| SEO QA gate | Partial checks only | Dedicated blocking gate missing |
| WordPress review draft | `seo-workspace-blog-draft` | Strong |
| GSC optimization analysis | Tools exist, skill missing | New skill needed |
| GA4/CRM conversion feedback | Conceptual only | New skill needed |
| End-to-end orchestration | Curriculum only | New orchestrator needed |

---

## 3. Proposed additional skills

### Priority 1 — Core classroom and daily-use skills

#### 1. `class4/ai-seo-page-inspector`

**Purpose**: Inspect one simple webpage from a URL or local HTML file and return a clear SEO report.

**Inputs**

- URL or local file
- Optional target keyword, audience, location, and conversion goal
- Optional known production domain

**Checks**

- HTTP status, redirect, indexability, canonical, robots directives
- Title and description
- H1–H3 structure and page topic clarity
- Main content and search-intent fit
- Internal/external links
- Images and alt coverage
- Structured data, with content-to-schema consistency
- Mobile/performance signals when tools are available
- Trust/evidence and conversion elements
- Obvious duplication, thin content, or stuffing

**Output**

- Page facts separated from interpretation
- Findings with severity: Critical / High / Medium / Low
- Evidence for every finding
- Prioritized fixes
- `PASS`, `NEEDS REVIEW`, or `BLOCK`
- JSON plus student-friendly Markdown

This should call the existing static audit workflow when the input is a static project.

#### 2. `class4/ai-seo-keyword-research-workbench`

**Purpose**: Turn a business brief and seed topic into a source-labeled keyword opportunity set.

**Key rule**: every metric or observation must have `source`, `observed_at`, and `confidence`. If no provider supplies volume, CPC, or difficulty, those fields remain blank—not estimated.

**Outputs**

- Cleaned seed terms
- Keyword clusters
- Intent and funnel stage
- Local modifiers
- User questions and supporting subtopics/entities
- Suggested page type
- Evidence source and confidence
- Primary/supporting keyword recommendation
- Explicit “classroom hypothesis” labels when applicable

The current student `keyword-research-skill` can remain as a simplified front end to this professional workflow.

#### 3. `class4/ai-seo-keyword-page-mapper`

**Purpose**: Compare keyword opportunities against the current website inventory before content generation.

**Outputs**

- Existing page inventory
- Primary query/topic assigned to each page
- Intent/page-type match
- Overlap/cannibalization warnings
- Decision for every opportunity: `CREATE`, `UPDATE`, `MERGE`, or `AVOID`
- Target URL/slug
- Internal-link recommendations
- Rationale and confidence

This is the most important missing bridge between keyword research and writing.

#### 4. `class4/ai-seo-evidence-registry`

**Purpose**: Build a reusable source of approved business facts for safe commercial SEO content.

**Fields**

- Claim/fact
- Category: service, location, price policy, credential, process, testimonial, result, contact, etc.
- Source URL/document/record
- Status: `VERIFIED`, `NEEDS VERIFICATION`, `PROHIBITED`
- Owner and last-reviewed date when available
- Allowed wording
- Notes/limitations

Downstream writers and QA gates must block unsupported commercial claims.

#### 5. `class4/ai-seo-content-brief-builder`

**Purpose**: Convert an approved page-map decision into a writing-ready brief.

**Outputs**

- Page purpose and audience task
- Primary/supporting terms
- Intent and page type
- Recommended title, slug, H1, outline, questions, entities/subtopics
- Required evidence and approved claims
- Prohibited/unverified claims
- Internal links and image needs
- CTA
- Metadata draft
- Schema recommendation only when supported
- Acceptance criteria for the writer and QA gate

#### 6. `class4/ai-seo-qa-gate`

**Purpose**: Validate a draft before WordPress handoff.

**Checks**

- Intent and page-type match
- Approved brief adherence
- Unsupported/fabricated claims
- Metadata and heading quality
- Keyword stuffing and unnatural language
- Duplication/cannibalization risk
- Internal links and image fields
- Schema consistency
- CTA accuracy
- Publication state and review requirement

**Result**

- `PASS`: safe to create a review draft
- `NEEDS REVIEW`: non-blocking editorial issues
- `BLOCK`: unsupported claims, wrong intent/page, unsafe schema, duplicate target, or attempted direct publication

### Priority 2 — Site-level operating skills

#### 7. `class4/ai-seo-technical-site-audit`

Crawl a small site and check status codes, redirects, canonicalization, robots, sitemap, indexability, duplicate titles/descriptions, heading issues, broken links, orphan-page evidence when crawl/sitemap data permit, structured data, mobile/performance data when available, and sitemap-versus-crawl discrepancies.

Do not claim full crawl coverage when authentication, JavaScript rendering, crawl limits, or robots rules prevent it.

#### 8. `class4/ai-seo-internal-link-planner`

Use the real page inventory and topical relationships to recommend source page, destination page, anchor concept, placement context, and rationale. Never invent destination URLs. Detect orphan candidates and excessive repeated exact-match anchors.

#### 9. `class4/ai-seo-serp-intent-analyzer`

Use current search results when available to classify dominant intent, common page formats, local-pack/video/forum/shopping features, freshness needs, and content gaps. Treat rankings as time- and location-sensitive observations, not universal facts. Do not scrape or imply data that the available tools did not retrieve.

#### 10. `class4/ai-seo-image-optimizer`

Generate reviewable filename, alt text, caption, dimensions/format recommendations, and page mapping from visible image evidence. Alt text must describe function/context rather than stuff keywords. Preserve privacy and uncertainty rules from the Class 4 curriculum.

### Priority 3 — Measurement and orchestration

#### 11. `class4/ai-seo-search-performance-analyzer`

Use real GSC data when connected. Keep page and query reports separate and preserve null/absent data. Identify:

- High-impression, low-CTR candidates
- Positions roughly 8–20 that may deserve improvement
- Query/page intent mismatch
- Declining pages
- Cannibalization signals requiring human review
- `UPDATE` opportunities instead of automatic new-page creation

Recommendations are hypotheses, not ranking promises.

#### 12. `class4/ai-seo-conversion-feedback-analyzer`

Combine SEO landing-page observations with available GA4/CRM outcomes. Distinguish visits, leads, qualified leads, quote requests, and confirmed sales/bookings. Never equate an inquiry with a booking. Recommend content/CTA improvements without inventing attribution.

#### 13. `class4/ai-seo-orchestrator`

Route requests into the correct safe workflow:

```text
Inspect page
→ research keywords
→ analyze intent
→ inventory/map pages
→ approve CREATE/UPDATE/MERGE/AVOID
→ build evidence registry
→ approve brief
→ draft
→ QA gate
→ save review draft
→ analyze measured feedback
```

The orchestrator should stop at each approval boundary and should never publish automatically.

---

## 4. Recommended architecture

Do not build one giant “SEO skill.” Use composable packets:

```text
business_brief.json
page_audit.json
keyword_research.json
site_inventory.json
keyword_page_map.json
evidence_registry.json
content_brief.json
article_draft.md
seo_qa_report.json
measurement_recommendations.json
```

Each skill should:

1. Declare required inputs.
2. Distinguish observed facts from AI interpretation.
3. Record sources and confidence.
4. Produce both human-readable Markdown and reusable structured JSON when practical.
5. Never fabricate keyword metrics, traffic, rankings, business claims, or analytics.
6. Preserve generation-versus-publication separation.
7. Support BrightClean as the classroom example without hard-coding it into the general implementation.

---

## 5. Build order

### Phase 1: Minimum useful Class 4 toolkit

1. `ai-seo-page-inspector`
2. `ai-seo-keyword-research-workbench`
3. `ai-seo-keyword-page-mapper`
4. `ai-seo-evidence-registry`
5. `ai-seo-content-brief-builder`
6. `ai-seo-qa-gate`

This phase supports the complete teaching path from inspection through safe draft approval.

### Phase 2: Site quality and content architecture

7. `ai-seo-technical-site-audit`
8. `ai-seo-internal-link-planner`
9. `ai-seo-serp-intent-analyzer`
10. `ai-seo-image-optimizer`

### Phase 3: Optimization loop

11. `ai-seo-search-performance-analyzer`
12. `ai-seo-conversion-feedback-analyzer`
13. `ai-seo-orchestrator`

---

## 6. Reuse versus change decisions

### Reuse unchanged initially

- `marketing/seo-workspace-blog-draft`
- `marketing/seo-keyword-content-excel`
- `web-development/website-seo-content`
- `class4/class4-ai-seo-curriculum-builder`

### Extend later

- `web-development/static-website-seo-audit`: emit normalized JSON and delegate from the new page inspector.
- `class8/keyword-research-skill`: turn into the student-friendly simplified mode of the new workbench.
- `web-development/seo-optimize`: route through audit, page mapping, and QA rather than jumping directly to edits.
- `marketing/seo-geo-growth`: keep GEO depth for Class 5 and add stronger source/confidence labeling.

### Do not duplicate

- Do not create another bulk Excel generator.
- Do not create another WordPress draft skill.
- Do not create a second generic website copywriter.
- Do not merge Class 4 SEO and Class 5 GEO into one classroom workflow.

---

## 7. Suggested first implementation slice

Build and test the first three skills using one BrightClean example:

1. Inspect an existing BrightClean page.
2. Research `move out cleaning san jose` and related terms with explicit source labels.
3. Compare the opportunity with the real BrightClean page inventory and decide `CREATE`, `UPDATE`, `MERGE`, or `AVOID`.

Acceptance criteria:

- No invented search volume, difficulty, CPC, traffic, or ranking.
- Page facts are visibly separated from recommendations.
- The mapper cannot recommend `CREATE` without checking existing pages.
- Every important recommendation includes a rationale.
- Output can feed the existing SEO console and later brief/writer stages.

After this slice is stable, add the evidence registry, brief builder, and QA gate.

---

## 8. Implementation status

### Phase 1 — Implemented

- `class4/ai-seo-page-inspector`
- `class4/ai-seo-keyword-research-workbench`
- `class4/ai-seo-keyword-page-mapper`
- `class4/ai-seo-evidence-registry`
- `class4/ai-seo-content-brief-builder`
- `class4/ai-seo-qa-gate`

### Phase 2 — Implemented

- `class4/ai-seo-technical-site-audit`
- `class4/ai-seo-internal-link-planner`
- `class4/ai-seo-serp-intent-analyzer`
- `class4/ai-seo-image-optimizer`

### Phase 3 — Implemented

- `class4/ai-seo-search-performance-analyzer`
- `class4/ai-seo-conversion-feedback-analyzer`
- `class4/ai-seo-orchestrator`

All thirteen Phase 1–3 skills use review-first boundaries, structured JSON handoffs, explicit evidence/limitations, and no automatic publication. The orchestrator routes work through the smallest valid workflow and preserves approval gates.
