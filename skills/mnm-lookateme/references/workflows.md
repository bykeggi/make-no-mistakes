# Scoped workflow playbook

## Editorial and topic planning

- Identify the target reader, search intent, primary question, brand relationship, source material and distinct value. Use representative live search results when needed; compare existing URLs and avoid competing pages targeting identical intent.
- Prefer useful topic clusters around substantive product capabilities: a foundational page and related answers that cross-link naturally. Keep a lightweight topic-to-URL map. Use descriptive anchors rather than exact-match anchor repetition. Verify destination relevance and existence; suggest unverified targets explicitly.
- For a requested publishing package, supply title, concise meta description, readable slug, body, relevant existing links and optional accurate schema type. For PRs retain the house headline and format. A page's SEO title may differ from the H1 if requested, but must be consistent with its content.
- Example illustrative topic cluster for a blockchain brand: smart contract language overview, compiler workflow, source verification, network security and migration questions. Each page answers a different question. Treat release dates, live features, and future roadmap as facts requiring confirmation, not evergreen assumptions.
- Prefer primary docs, explorer evidence, release artifacts and named independent reporting. For crypto explain risk, uncertainty and technical limitations; do not turn educational content into investment promises. Keep paid placement attribution accurate.

## Editorial lifecycle and review cadence

- Research before drafting: identify the audience question, natural query variants, representative results, existing brand URLs and a differentiated answer. Use Search Console for owned-site query evidence when authorized; use external keyword estimates only with their source and limitations. For new or low-data topics, distinguish strategic relevance from measured demand. Record the proposed primary topic and avoid duplicating existing intent.
- Draft and review: deliver the requested content, with an answer near the start, clear explanations, practical examples where useful, primary evidence, accurate status and relevant metadata. Check proposed links against available evidence; label unverified destinations. Do not append a lengthy audit to every blog.
- Suggested review intervals, relative to publication, not guarantees or automatic schedules:
  - Days 1–3: inspect public accessibility, canonical, indexing directives and discovery; check index status if Search Console is available.
  - Day 7: inspect available impressions, queries and clicks; mark missing data NOT MEASURED.
  - Day 14: assess query relevance, CTR and average position when enough comparable data exists.
  - Day 30: compare performance and identify evidence-supported improvements; defer changes if data is insufficient.
- Diagnose before revising: no impressions may reflect discovery, indexing, demand or other factors; do not infer a cause without evidence. Impressions with low CTR may warrant reviewing title and snippet against query intent. Relevant clicks with weak engagement may warrant reviewing the answer, usability or next step. Treat these as hypotheses, not automatic fixes.
- Keep a lightweight record of URL, publication date, primary topic, baseline, measurement period, source, observed metrics, change and follow-up. For AI discovery record actual cited URLs and reproducible prompt conditions, not a speculative GEO score. Do not create recurring tasks, submit indexing requests or edit published pages without applicable authorization.

## Technical inspection

- For the authorized public page: verify final HTTP status, redirect path, canonical target, robots directives and indexability intent, internal discovery and sitemap inclusion when applicable. Confirm actual index status only with suitable evidence such as Search Console URL Inspection; a 200 response, sitemap or crawler success is not proof of indexation.
- Check unique descriptive title and page heading, useful description, semantic hierarchy, links, image alt text, mobile readability, content parity, Open Graph data where relevant, and accurate structured data. Verify JSON-LD in raw HTML and rendered DOM or a suitable rich-results validator; static fetch alone cannot rule out client-generated markup.
- When relevant measure LCP, INP and CLS from field data and use Lighthouse/DevTools to diagnose lab issues; do not claim field INP from a lab proxy. Record device, test conditions and tool. Refer to mnm-millisecond-performance-engineering for optimization decisions. Avoid repeated broad crawls, expensive tests or redesigns.
- For larger public crawls explicitly bound host, pages, concurrency, exclusions and access. Respect robots rules and rate limits; omit private/admin/auth/API endpoints. Do not collect sensitive content or send it to third-party tools. Use no-save or approved local storage when necessary. Inspect installed versions and tool documentation before execution.
- For comparisons use the same URL scope, environment, device and settings. Distinguish new regressions, resolved issues and unmeasured checks. Do not infer deployment authorization.

## Authority and distribution

- Determine if an authority gap is evidenced; do not chase backlinks for pages with indexing or intent problems. Improve relevant internal links first. Seek genuine editorial mentions, useful docs, original research, integrations and partner references; use outreach only with authorization.
- Check relevance, editorial quality, destination, disclosure and link risk. Paid/sponsored or compensated placements require qualifying link attributes where applicable. Avoid purchased ranking links, spam networks, fake reviews and excessive exchanges. Separate earned independent coverage from owned, sponsored and syndicated distribution. For link recommendations provide only relevant links and risk labels when requested or established.
- Repurpose approved content into only requested channels and keep platform-specific format and claims. Never confuse social views or syndicated copies with organic search conversions or independent citations.

## Measurement and evidence

- Search Console: impressions, clicks, CTR, average position by relevant page/query, device, country and period, plus indexation and manual action reports. Compare like-for-like periods and account for seasonality, releases, query mix and reporting delays. Average position is aggregated, not a universal live rank.
- Analytics: organic landing sessions, engagement, relevant conversion events, referral traffic; distinguish observed attribution from causality. Third-party keyword volumes and authority scores are estimates, not official search metrics.
- AI search: track defined prompts and citations across named engines, date, location/settings where relevant; record sources and repetition limits. A single sampled answer is not a durable rank. Do not invent baseline or traffic attribution.
- Report format: URL | issue ID | evidence and timestamp | status | impact | recommendation | minimum verification (subject to authorization). Prioritize confirmed access/indexability and material user issues; separate policy violations from optional enhancements. Stop when the assigned outcome is delivered; disclose limitations.
