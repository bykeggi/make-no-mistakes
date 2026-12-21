# Scope, interface and acceptance

## MNM-02 — Independent acceptance


Keep visual, functional and performance acceptance independent. Assess actual behavior as well as appearance. Record what the human accepted, the evidence and named exceptions. When the owner accepts the reviewed scope except for named exceptions, preserve the other accepted items within that scope. Silence implies no additional acceptance. Reopen only the exceptions and evidence invalidated by a directly affected dependency. Keep local manual acceptance, deployment health, and live functional and performance acceptance distinct. Production closure requires applicable human acceptance of the outstanding corrections after authorized deployment. Delegated verification supplies evidence for that decision. See MNM-17 and MNM-30.



## MNM-14 — Product and feature impact isolation


Scope implementation, migration, verification and release to the authorized product and feature. Inspect relevant consumers before editing shared dependencies. Shared infrastructure grants no cross-product data, access, financial or business authority. Preserve unrelated products and accepted behavior. Stop before an architectural change or integration beyond approved scope. See MNM-18, MNM-20 and the worktree controls below.



## MNM-16 — Prerequisite validation and batch blocker resolution


Batch known prerequisites and compatible versions, permissions, extensions, configuration, environment, dependencies and isolation before costly execution. Prefer the cheapest sufficient checks. Reuse identities, prerequisites, fixtures and intermediate artifacts already established. If concurrent checks need committed synthetic state and rollback-only fixtures cannot support them, use a separately authorized disposable isolated clone. Preserve the retained baseline and relevant cleanup evidence.

When repeated ordinary failures reveal one affected contract, do a bounded read-only audit of the confirmed related paths, alternate entrypoints and bypass conditions. Distinguish source-confirmed from runtime-confirmed failures, identify the minimum coherent correction and surface material approval dependencies. Resolve the authorized related findings together where safe. Preserve all real stop gates and avoid a wider audit.

**Refinement 9 — Consolidated Compatibility Decisions and Bounded Implementation Discretion.** Resolve related functional constraints, architecture, security, material exceptions and delegated routine details together. Within explicitly approved bounds, avoid repeated approvals for routine implementation. Stop for material architecture, permissions, security, data integrity, approved scope or requirement changes. No unrelated discretion. Consolidate recurring related defects only within a bounded contract and preserve safety stops. R26 final §9; R21 “MNM Learning Registry Update” §3. DEE and Lean Execution, overlaps 19/20.



## MNM-17 — Functional verification and historical reconciliation


Separate functional behavior, historical reconciliation and production activation. Preserve historical records, legitimate liabilities and excluded requirements. Use authorized isolated synthetic fixtures where independent work can continue. Give acceptance checks stable IDs, evidence method, scope and status. Preserve previously supported PASS results unless a changed dependency invalidates them, and preserve historical failure evidence for valid exclusions. When verification is authorized, complete safe independent checks despite ordinary failures. Record the precise dependency for checks blocked or not run. Stop on a genuine safety, authority or isolation issue.

Distinguish source inspection, mocked execution, actual component/browser interaction, isolated persistence, role/authority checks, artifact observations and production behavior. Evidence does not establish more than its method covers. Acceptance remains human even when verification is delegated. Apply MNM-15 to browser adoption and MNM-30 before final acceptance.

**Refinement 10 — Route Classification and Security Predicate Validation.** Before costly build, deployment or activation, use authorized minimum deterministic positive/negative/boundary checks for document/nested/extensionless paths, static assets, dots/encoding and excluded routes; validate escaping, normalization and classification. Syntax is insufficient. Preserve runtime enforcement verification after activation. R26 final §10 and “Additional Security and Artifact Compatibility Refinements” §2 F. DEE and Break Me Not; overlaps 16/25.



## MNM-18 — Semantic scope and boundary preservation


Read global, shared, central, universal and platform-wide in the established product, workflow and feature boundary. Preserve intentional separations as architectural constraints. Reassess repeated secondary blockers before expanding work. Preserve presentation-only requirements without changing business rules or delegated authority. Apply MNM-20 when semantics, shared dependencies or responsibilities could change the business boundary.

**Refinement 4 — Context-Aware UI Optionality and Control Usability.** Determine actual field purpose, distinguish discretionary customization from optional system-requested data, retain meaningful required indicators, and keep field wording independent of validation, persistence, submission and permission. Size proportionately to purpose, content and layout, preserving accessible pointer/keyboard interactions, visual/disabled state, responsive spacing and touch target. Allow useful preparatory input even when Save is disabled, subject to real loading, processing, authorization and validation restrictions. Diagnose cause before cosmetics. Independently accept visual and functional dimensions; no broad redesign. Classify by actual purpose. Avoid redundant optional indicators for discretionary customization, such as custom version names and labels. Use `(optional)` for nonmandatory referral and invitation codes. Clearly communicate that system-requested nonmandatory information can be omitted when this is unclear. Preserve required-field indicators, validation, accessibility, persistence and interaction eligibility independently of wording.

**Refinement 5 — Shared UI Correction Propagation.** Identify equivalent components, tokens, styles, layouts, themes and states through bounded discovery. Prefer shared correction; update equivalent separate implementations where applicable. Preserve intentional differences, explicitly restricted scope, data, validation, navigation, permissions, accessibility and product/worktree boundaries. Apply approved branded app-controlled notifications and dialogs consistently, preserving cancellation and destructive safeguards; browser-controlled security/navigation dialogs are exceptions. Report and manually accept affected authorized surfaces; obtain approval before modifying out-of-scope equivalents.



## MNM-19 — Authorization consolidation and executable task completion


Identify genuine authorization and dependency gates before issuing a task. Combine necessary authorized steps for one usable outcome, and avoid known approval dead ends and ceremonial phases. Preserve prior work, checks and environment. A fix-only task may include necessary local build or preview activation only when explicitly authorized, with a compatible incumbent and rollback path under MNM-15. Agent testing, documentation, production activation, migrations and other consequential actions retain their own gates. Keep verification separate by default. Combined verification requires specific express authorization and defined bounds. After acceptance, the coordinator prepares the next authorized outcome without redundant approval. Executing agents stop at their assigned boundary.



## MNM-20 — Mandatory Semantic Scope Clarification and Multi-Product Boundary Enforcement


Clarify unresolved material terms and definitions before assigning or performing work. Recover known decisions first and ask only if necessary. Verify product, actor, role, resource, records, readers/writers, entitlement, funder, beneficiary, authority, accounting and items that must remain separate. Transfer exact confirmed scope, exclusions and preserved behavior into prompts and compare actual implementation and human business acceptance against it. Stop at unexpected cross-product dependencies or repeated drift. Preserve successful work and diagnose the precise affected path rather than broad recovery. Rollback does not cancel the underlying requirement.

Use authoritative source lineage, transaction and entitlement records for renamed, hidden, relocated or superseded features. Before retiring financial or authorization paths establish actual callers, deployed reachability and effective permissions. Keep current mutation authority distinct from historical financial ownership. Revalidate authority at execution and within the protected transaction where concurrent ownership changes matter. Retain historical beneficiary, customer funds, proven records and obligations. Common commission destinations, labels or infrastructure do not establish shared ownership. See MNM-14, MNM-18 and MNM-21.



## MNM-30 — Mandatory Post-Implementation Adversarial Challenge


Every implemented fix or feature requires a proportionate Break Me Not challenge before final acceptance. Include branding and visual changes, interface corrections, performance, security, auth, database/API, integrations and changes to accepted functionality. Secure-by-default design continues from the outset. Apply MNM-26’s independent challenge method at the post-implementation checkpoint. If applicable Break Me Not instructions are unavailable, disclose that and leave the challenge pending. Record no activation or acceptance for missing evidence.

Use an authorized fix-only implementation handoff, followed by challenge planning, user manual testing or explicitly authorized agent testing, human acceptance, and the accepted checkpoint and closure. Activating the challenge is a planning requirement. Agent testing requires separate explicit authorization. Preserve safe environments, synthetic records, worktree, release and existing acceptance boundaries. Keep fixes, builds, commits, deployment and documentation separate where their gates require. Apply DevTools-first where relevant. Do not expand a bounded challenge into a comprehensive audit.

Use actual risk, exposure and impact and reuse valid evidence. For branding/text inspect consistency and unintended changes, including responsive layouts, equivalent authorized shared components, accessibility, controls and intentional visual differences. For interface consider interaction and accessibility. For functional changes consider expected behavior, edges and regressions. For performance consider latency, correctness and stability. For security consider trust boundaries and allowed/denied behavior. For infrastructure consider integrity, isolation, recovery and failure handling.

Record scoped MNM-26 statuses and evidence, limiting PASS to observed checks. On failure diagnose from evidence, get authorization for a targeted correction and repeat only affected challenge scope. Untested/blocked material requirements stay open. Investigate confirmed problems, propose proportionate preventive rules and obtain human approval for durable improvements. Preserve proven guidance. Closure requires applicable challenge requirements addressed and final human acceptance. MNM-26 governs how, MNM-30 governs when.

*Policy provenance:* Canonical MNM-02, 14, 16–20 and 30. Foundation and Roadmap §03; Roadmap Additions 12–14; Roadmap Update 15–20 §1 and MNM-20; Roadmap Update 21–24, learning updates; Roadmap Additions 26–27, refinements 4, 5, 9 and 10; Mandatory Post-Implementation Adversarial Challenge §§1–8.
