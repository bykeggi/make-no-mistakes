# Performance procedure

## Objective and authority
Aim for no perceptible waiting on ordinary interactions and warm navigation, and the shortest safe actual completion time on cold loads and remote operations. Never promise zero latency. Do not disguise latency with animation, fake completion, stale data, or skeletons. Preserve approved functionality and visuals. Apply the existing development execution, lean execution, worktree and explicit request rules. This skill does not authorize tests, profiling runs, builds, schema changes, deployment, external calls or broader scope. Use existing evidence first; obtain explicit authorization for new measurements when required. Keep existing local previews available after task completion; do not terminate healthy processes or change their configuration without cause and authority.

## 1. Define the latency contract
Identify the exact affected route/action, user-visible start and finish, cold/warm state, data size, device/network and environment. Use these provisional budgets for ordinary workloads; adjust explicitly for measured constraints, not to hide failure. Target p75 for representative end-to-end samples, report p95 when sample size supports it; never infer percentiles from a single visit.

| Metric | Target |
|---|---:|
| Input to meaningful visual feedback | 50 ms |
| Warm cached navigation to usable content | 100 ms |
| Routine database query execution (excluding network) | 50 ms |
| Routine server action to confirmed response | 300 ms |
| Cold uncached dashboard to usable content | 800 ms |
| Credential submission to usable authenticated dashboard | 1000 ms |

Treat targets as aspirational, not universal guarantees. External providers, MFA, network distance, large datasets and device constraints can exceed budgets. Report actual constraints. Do not confuse INP, LCP, TTFB or server timings with end-to-end completion. Aim for good field Core Web Vitals (INP <=200 ms, LCP <=2.5 s, CLS <=0.1 at p75) alongside stricter interaction-specific goals.

## 2. Locate the critical path
Read only relevant existing timing logs, route/action code and directly implicated dependencies. Separate compilation, network/queue, auth, database execution and round trips, serialization, transfer, hydration, main-thread work and visible content. Identify overlapping spans; do not add overlapping timings as if sequential. Compare cold and immediate warm visits to the same route. Distinguish first usable content from fully fresh data and confirmed mutation. Do not extrapolate development compilation into production latency.

If evidence is insufficient, identify the smallest missing trace that changes the next decision. When measurement is explicitly authorized, use the procedure in [Minimal latency measurement](measurement.md). Otherwise stop at the evidence gap or implement only a confirmed source-level bottleneck. Never repeat a broad audit or optimize by guesswork.

## 3. Remove the largest confirmed cost first
Read [Targeted stack playbook](stack-playbook.md) only for implicated layers. Prioritize removing unnecessary work and critical-path round trips before adding caches, infrastructure or complexity. Parallelize independent work only after required authorization and dependency checks. Keep shared layouts stable; isolate state and defer noncritical code/data. Use existing framework caches and prefetch mechanisms only when their freshness and isolation contracts are known. Preserve pagination, error states and accessibility. Do not introduce a new caching framework, bundler, dependency, migration or architectural rewrite without authorization.

## 4. Make normal interactions feel immediate
Respond to input locally within the next available paint where feasible. Keep existing content usable while safe background refresh runs; distinguish stale from fresh when material. Prefetch likely routes only within approved resource budgets and tenant boundaries. Never prefetch a mutation. Use optimistic state only for reversible, explicitly supported operations with reconciliation and rollback; do not show unconfirmed financial, permission, destructive or security operations as successful. Preserve focus, keyboard behavior, navigation history and pending/error feedback. Avoid global loading overlays and full-document reloads when targeted updates suffice, but do not remove necessary progress indications.

## 5. Protect correctness and security
Never skip session validation, authorization, RLS, CSRF/origin checks or required freshness to meet a budget. Scope private caches to verified account/tenant, resource and relevant permissions; invalidate on mutation, identity/permission change and logout. Do not cache secrets or expose private data via shared public caches. Preserve transaction atomicity, idempotency, concurrency safeguards and accurate balances. Do not add arbitrary TTLs, unbounded prefetch or polling. Avoid premature success, race conditions and stale responses overwriting newer state.

## 6. Finish with evidence, not claims
Implement the smallest confirmed correction within the authorized scope. Leave final acceptance to the human owner. Explicitly authorized agent verification may supply evidence; it never replaces that decision. When authorized, compare like-for-like baseline and post-change timings, report regressions and remaining budget misses. Record development and production evidence separately. Do not declare no-visible-latency achieved from source inspection alone. Report exact changed symbols, selective release hunks, evidence and unresolved bottleneck. Use the existing DEV1 contract where applicable. For full reports, record confirmed bottlenecks with evidence in DONE, timings in CHECK and outstanding work or unmeasured conditions in LEFT. For fix-only handoffs keep the short schema and note remaining evidence in LEFT. Do not invent measurements or add a CAUSE field. Stop after the bounded task; do not automatically update documentation, commit, deploy or reopen accepted features.


## MNM-10 — Intermediate rendering and change acceptance

Deliver usable first render in the correct route and theme. Avoid blank frames, default-theme flashes, partial initialization and readiness before usability. Fetch essential data together where dependencies and authority permit, remove unrelated waits and retain usable context-valid content across refresh/navigation. Preserve identity, freshness, authorization and accepted functionality. Avoid unnecessary remounts, fetches and loading layers. A quick theme-preserving acknowledgment is a candidate technique when useful. Feedback must reflect the actual pending, failed or confirmed state and add no artificial delay. Apply MNM-13 and MNM-22.

A performance fix still requires the proportionate post-implementation challenge under MNM-30. Include real latency, correctness, stability and applicable regressions. Explicit authority is required for agent testing. If mnm-break-me-not is unavailable, record the challenge as pending and disclose the limitation. Preserve final human acceptance.
