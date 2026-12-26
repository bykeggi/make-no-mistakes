# Runtime identity, release and recovery

## MNM-03 — Healthy preview preservation


Keep a healthy, compatible preview available after work. Restart, reconfigure or terminate it only when necessary and authorized. Preserve the application/data pair, relevant configuration, backing data and recoverability. Isolate risky recovery or activation from the incumbent under MNM-15.



## MNM-04 — Operational evidence and reuse


Record the procedure that actually worked, what failed, the failure stage, relevant environment and reusable intermediate results. Transfer the smallest sufficient checkpoint and accepted evidence. Reuse proven procedures and artifacts when their prerequisites still hold. Record invalidating changes and material uncertainty.



## MNM-05 — Material recovery stop gates


Stop infrastructure recovery at the first material safety, compatibility, isolation, authority or scope blocker. Preserve working services, intermediate results and diagnostic evidence. Resume at the precise failed step once the dependency is resolved. Avoid speculative changes, repeated reconstruction or uncontrolled retries. Separate a material stop from an ordinary in-scope failure in an independent authorized check under MNM-17.



## MNM-06 — Immutable artifacts and execution evidence


Bind an immutable release artifact to the verified source, profile and build inputs. Record explicit execution markers and actual exit statuses for the relevant build, package and activation stages. Establish live baseline, ancestry and preservation before selecting a release candidate. Keep the artifact and rollback point, reject incompatible candidates and separate integration, artifact readiness, activation and acceptance. See the release discipline below and MNM-15.

**Refinement 3 — Build Profile and Artifact Consistency.** Separate build/runtime configuration and artifacts by dev/preview/staging/production. Fingerprint profile inputs, verify actual required and excluded output, and gate artifact integrity and compatibility independently of flags, aliases and compile success. Preserve incumbent and evidence on rejection. Reuse only established compatible identity and avoid additional builds without changed prerequisites. Keep dev-only functions and exceptions out of production.



## MNM-07 — Activation and business acceptance


Report build and artifact readiness, staging, runtime activation and business acceptance as separate states. Verify deployment health and the affected business surfaces independently when authorized. A coordinated data transition must also meet MNM-23; a running service alone supplies no business acceptance evidence.



## MNM-15 — Working preview continuity and runtime recoverability


Preserve a compatible working runtime/data pair, service configuration, volumes, startup and recovery procedures. Fence automatic jobs, provider calls and financial side effects when starting previews. Protect unrelated work and the incumbent. Reuse compatible artifacts and continue at the precise failed step. Tie candidate activation to MNM-06 integrity, MNM-19 authorization and MNM-25 security compatibility. Successful compilation, activation, browser adoption and user acceptance each require their own evidence.

**Refinement 1 — Deterministic Scope-Isolated Runtime Activation.** Establish verified compatible incumbent and baseline. Use whole files only when wholly authorized; otherwise isolate with a reviewed patch and verify target, identity, integrity, unique application context and resulting source. Preserve unrelated edits and stop if isolation cannot be ensured. Fingerprint build-relevant inputs, reuse compatible artifact, skip blocked/failed/incomplete/unchanged/duplicate or prerequisite-failing candidates. Automate local activation only when explicitly authorized and eligible. Verify process/candidate readiness and outcome; preserve incumbent, rollback, intermediate results and evidence. Resume precise failure without uncontrolled retry. Keep activation distinct from manual and production acceptance.

**Refinement 2 — Browser Adoption and Runtime Consistency.** Separate source, artifact, active runtime, loaded resources and stale state. Correlate minimal cache-disabled reload, network or application-state evidence with actual build and assets. Preserve successful layers; do not assume cache causation or repeat edits/builds/restarts when browser adoption explains the symptom. Establish user-facing behavior and record unresolved cause separately from acceptance.



## MNM-23 — Database Migration and Cutover Safety


Verify deployed baseline, installed migration history, exact compatible old/new application and schema versions, release order, permissions and recovery. Preserve already applied migrations. Prefer compatible additive transitions where appropriate. Inventory affected entrypoints, readers, writers, callbacks and obligations. Protect signed historical data, totals, balances, customer/product separation, provenance, liabilities, holds and in-flight operation disposition. Keep new consequential writers inactive until authorized coordinated activation.

Fence or quiesce affected writers, take and reconcile the final authoritative snapshot, initialize idempotently, verify invariants and coordinate authoritative reader/writer routing. Prevent mixed state, post-retirement writes and stale fallback. Maintain durable routing for unresolved operations and preserve last safe rollback checkpoint and artifact. After irreversible effects, stop affected traffic and recover forward from durable evidence. Never restore stale values over committed effects. Keep implementation, isolated verification, reconciliation, production approval and live cutover separate. Mark rehearsal evidence only for its actual conditions. Production cutover and recovery in the sources remain provisional. In these and peer financial/provider source cases, isolated implementation or mocked responses establish neither historical settlement reconciliation nor live acceptance.

*Policy provenance:* Canonical MNM-03–07, 15 and 23. MNM_Foundation_and_Roadmap.docx §§02–03; MNM_Roadmap_Update_15-20_and_Full_Policies.docx §1; MNM_Roadmap_Update_21-24_and_Policy_Enhancements.docx, MNM-23; MNM_Roadmap_Additions_26-27_and_Complete_Policies.docx, refinements 1–3 and 7.

## Production-baseline and release isolation

When separate worktrees exist to protect a deployed application, **do not assume an integration/verification branch is a deployable release source**. Recover the project's historically approved release procedure before recommending a build or deployment. Preserve these safeguards unless the user explicitly approves a change:

1. **Verify the live baseline first.** Establish the actual deployed commit, artifact/build identifier, active release location, and rollback target from current read-only production evidence. Label older records as record-based, not current proof.
2. **Check ancestry and feature preservation.** Before selecting a release source, compare it against the verified production baseline. If the candidate omits existing production commits, files, or behavior, **stop**; do not package or deploy it merely because integration tests passed.
3. **Keep integration separate from release.** A shared integration checkpoint proves compatibility, not deployability. When the established project procedure uses dedicated release-candidate worktrees, prepare an explicitly authorized candidate from the exact production baseline and apply only the approved, committed feature diffs. Do not silently merge full branches or import unrelated histories.
4. **Protect source worktrees.** Build from an isolated copy of the selected immutable commit. Keep temporary build settings and generated artifacts outside tracked source. Never use an artifact build as permission to fix or refactor application code.
5. **Deploy only via verified gates.** Follow the project's existing artifact integrity, environment/configuration, staging, activation, health-check, and rollback procedures. Prefer a new release location over overwriting the active release. Require explicit authorization for production changes.
6. **Verify affected products independently.** If multiple apps, hostnames, or services share deployment infrastructure, verify each retains its intended interface and functionality. An isolated worktree alone does not guarantee production isolation.
7. **Do not universalize one project's mechanics.** Release directories, hostnames, service names, scripts, build flags, and exact branching conventions belong in project documentation. The universal rule is to **recover and enforce the proven project-specific workflow**, not invent a new mandatory integration branch.

If historical evidence is incomplete, ask for a narrow read-only history/deployment investigation before proposing a release. Clearly distinguish local commit, integration PASS, artifact BUILD GO, staging readiness, and production DEPLOYMENT GO.

## Release baselines, evidence and recoverable runtime

**Refinement 11 (R01) — Release Baseline Integrity.** Construct correction releases from the actual deployed production baseline. Preserve previously released functionality even when an older local preview lacks it. Verify exact approved source deltas against the retained production source inventory. Apply selective changes to mixed-purpose files rather than copying entire modified files. Never treat the current dirty worktree as an automatically authorized release candidate.

**Refinement 12 (R02) — Release Identity and Evidence Integrity.** Bind release authorization to the canonical source fingerprint, BUILD_ID, archive checksum and archive size. Treat machine-generated manifests as authoritative over manually transcribed identifiers. Reconcile conflicting identifiers before deployment. Preserve immutable source inventories, artifact manifests and deployment evidence. Do not rebuild an otherwise valid artifact solely to correct a reporting discrepancy.

**Refinement 13 (R03) — Artifact Layout and Dependency Trace Integrity.** Validate artifact directory structure and dependency-trace completeness. Identify dependencies copied outside the expected runtime layout. Determine whether unexpected files are required by the actual execution mode before removing or quarantining them. Distinguish development-preview from production-standalone requirements. Prefer reversible quarantine over deletion when recovery is authorized. Reuse valid compiled artifacts when integrity can be restored without rebuilding. Never bypass artifact-integrity gates to activate a candidate.

**Refinement 14 (R04) — Cross-Platform Deployment Path Integrity.** Validate path semantics across local shells, containers, SSH and remote operating systems. Prevent unintended argument conversion at cross-platform execution boundaries. Verify remote script syntax, path assignments, ownership, permissions and checksums before privileged execution. Correct deployment-script defects independently of valid application artifacts. Do not rebuild or reupload unaffected artifacts when only activation tooling requires correction.

**Refinement 16 (R06) — Runtime Process Lifecycle.** Ensure required runtime processes survive completion of their launching agent session. Handle recoverable socket and stream errors without terminating the entire service. Verify process identity, listener ownership and readiness. Use bounded readiness checks rather than indefinite polling. Recover failed supporting processes without restarting unaffected applications. Preserve existing runtime identities and rollback references. Do not terminate healthy processes during unrelated development tasks.

**Refinement 24 (R14) — Production Static Asset Delivery Integrity.** Production availability must include required CSS, JavaScript and other critical resources, not only the document response. Verify that referenced assets belong to the active release. Distinguish stale browser references from current-release delivery failures. Verify relevant asset content types, response completeness and delivery behavior. Do not rely exclusively on HEAD requests when investigating incomplete resource delivery. Correlate failed resources with timestamps, exact failure reasons and available server logs. A successful retry does not invalidate a previously observed delivery failure. Avoid cache purges or asset routing changes without a confirmed cause.
