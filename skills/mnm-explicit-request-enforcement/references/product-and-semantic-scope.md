# Product and semantic scope

## MNM-14 — Product and feature impact isolation


Scope implementation, migration, verification and release to the authorized product and feature. Inspect relevant consumers before editing shared dependencies. Shared infrastructure grants no cross-product data, access, financial or business authority. Preserve unrelated products and accepted behavior. Stop before an architectural change or integration beyond approved scope. See MNM-18, MNM-20 and the worktree controls below.



## MNM-18 — Semantic scope and boundary preservation


Read global, shared, central, universal and platform-wide in the established product, workflow and feature boundary. Preserve intentional separations as architectural constraints. Reassess repeated secondary blockers before expanding work. Preserve presentation-only requirements without changing business rules or delegated authority. Apply MNM-20 when semantics, shared dependencies or responsibilities could change the business boundary.

**Refinement 4 — Context-Aware UI Optionality and Control Usability.** Determine actual field purpose, distinguish discretionary customization from optional system-requested data, retain meaningful required indicators, and keep field wording independent of validation, persistence, submission and permission. Size proportionately to purpose, content and layout, preserving accessible pointer/keyboard interactions, visual/disabled state, responsive spacing and touch target. Allow useful preparatory input even when Save is disabled, subject to real loading, processing, authorization and validation restrictions. Diagnose cause before cosmetics. Independently accept visual and functional dimensions; no broad redesign. Classify by actual purpose. Avoid redundant optional indicators for discretionary customization, such as custom version names and labels. Use `(optional)` for nonmandatory referral and invitation codes. Clearly communicate that system-requested nonmandatory information can be omitted when this is unclear. Preserve required-field indicators, validation, accessibility, persistence and interaction eligibility independently of wording.

**Refinement 5 — Shared UI Correction Propagation.** Identify equivalent components, tokens, styles, layouts, themes and states through bounded discovery. Prefer shared correction; update equivalent separate implementations where applicable. Preserve intentional differences, explicitly restricted scope, data, validation, navigation, permissions, accessibility and product/worktree boundaries. Apply approved branded app-controlled notifications and dialogs consistently, preserving cancellation and destructive safeguards; browser-controlled security/navigation dialogs are exceptions. Report and manually accept affected authorized surfaces; obtain approval before modifying out-of-scope equivalents.



## MNM-20 — Mandatory Semantic Scope Clarification and Multi-Product Boundary Enforcement


Clarify unresolved material terms and definitions before assigning or performing work. Recover known decisions first and ask only if necessary. Verify product, actor, role, resource, records, readers/writers, entitlement, funder, beneficiary, authority, accounting and items that must remain separate. Transfer exact confirmed scope, exclusions and preserved behavior into prompts and compare actual implementation and human business acceptance against it. Stop at unexpected cross-product dependencies or repeated drift. Preserve successful work and diagnose the precise affected path rather than broad recovery. Rollback does not cancel the underlying requirement.

Use authoritative source lineage, transaction and entitlement records for renamed, hidden, relocated or superseded features. Before retiring financial or authorization paths establish actual callers, deployed reachability and effective permissions. Keep current mutation authority distinct from historical financial ownership. Revalidate authority at execution and within the protected transaction where concurrent ownership changes matter. Retain historical beneficiary, customer funds, proven records and obligations. Common commission destinations, labels or infrastructure do not establish shared ownership. See MNM-14, MNM-18 and MNM-21.

*Policy provenance:* Canonical MNM-14, 18 and 20; MNM_12-14_Roadmap_Additions.docx, MNM-14; MNM_Roadmap_Update_15-20_and_Full_Policies.docx, MNM-18 and 20; MNM_Roadmap_Additions_26-27_and_Complete_Policies.docx, refinements 4–5.

## Navigation integrity and equivalent surfaces

**Refinement 20 (R10) — Navigation Destination and Prefetch Integrity.** Validate navigation destinations against the current product, tenant, role and route context. Do not expose links solely because they exist in a shared component. Remove unavailable destinations from rendering and prefetch eligibility. Preserve intentional differences between the primary application, commerce surfaces and independent products. Maintain clean canonical URLs across navigation, refresh and authentication transitions. Treat background prefetch failures as legitimate navigation-integrity defects. Preserve previously accepted navigation behavior during subsequent releases.

**Refinement 21 (R11) — Shared UI Correction Propagation (cross-surface).** Extends MNM-18/20; additive to existing Refinement 5. Equivalent UI behavior may exist across independently implemented components, not only shared components. Identify directly equivalent UI implementations when correcting an approved cross-surface behavior. Do not assume fixing a shared component automatically resolves every equivalent surface. Preserve intentional visual, functional, permission and product differences. Avoid unrelated redesigns and component consolidation. Propagate corrections only within the explicitly approved scope. Report equivalent implementations that require separate authorization.
