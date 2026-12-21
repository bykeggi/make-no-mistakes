# Targeted stack playbook

Apply only to measured or source-confirmed bottlenecks; verify framework version and existing contracts before choosing APIs.

## React and browser
- Isolate rapidly changing state to the smallest subtree. Preserve stable keys and avoid unnecessary remounts. Remove duplicate derived state; memoize expensive repeated computations only when evidence supports it. Group repeated list lookups in one pass. Avoid blanket memoization.
- Reduce initial client JavaScript: keep server-only work on server, lazy-load noncritical dialogs/editors, avoid broad barrel imports where implicated. Preserve accessibility and error boundaries. Virtualize large lists only when needed and compatible with navigation and accessibility.
- Avoid long main-thread tasks, synchronous layout thrashing and excessive hydration. Batch appropriate updates; use transitions for nonurgent work without masking actual completion. Preserve visible content and focus.

## Next.js
- Distinguish dev compiler costs from production runtime. Inspect directly implicated import chains and repeated invalidation. Do not switch bundlers or build modes without authorization.
- Keep persistent layouts stable. Use supported Link/router prefetch and streaming boundaries where safe; do not force dynamic private routes into public static caches. Start independent reads early after required auth; reuse verified identity and request-local reads without bypassing checks.
- Avoid server-action redirect/render waterfalls and redundant router.refresh calls when existing invalidation suffices. Reconcile confirmed mutations with targeted data updates. Choose cache/revalidation APIs appropriate to installed version and data scope; do not enable Cache Components globally by assumption.

## Supabase/PostgreSQL and APIs
- Identify actual round trips and query execution separately. Select only needed fields, use bounded pagination, eliminate N+1 and duplicate counts, reuse authorized reads and parallelize independent queries. Preserve exact totals when required.
- Inspect existing query plans/indexes when authorized. Prefer selective indexes matching predicates, joins and ordering; account for write overhead. EXPLAIN ANALYZE executes the statement: never run it on mutations or production without specific authorization and safeguards. Do not add migrations by assumption.
- Preserve RLS and tenant filters; never replace user-scoped access with service-role access merely for speed. Use existing connection pooling appropriately. Do not introduce privileged RPCs or combine transactions without reviewing security and atomicity and obtaining scope authorization.

## Network and deployment
- Reduce redundant payloads, request waterfalls and avoidable cross-region hops. Compress and cache public immutable assets using existing infrastructure. Distinguish remote provider latency from local processing. Do not change hosting, database region, CDN, production configuration or external service usage without explicit authorization.
