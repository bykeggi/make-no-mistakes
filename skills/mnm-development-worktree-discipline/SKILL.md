---
name: mnm-development-worktree-discipline
description: Proactively plan and enforce folder-first, context-efficient Git worktree and feature isolation for software development, including single-worktree projects. Use before coding-agent prompts, implementation planning, debugging, reviews, corrections, integration and release work. Prefer one agent with narrow feature folders and targeted reads over unnecessary subagents. Preserve accepted baselines, uncommitted work, project boundaries, shared dependencies and authorization gates; create worktrees on demand when isolation provides real value.
---

# MNM Development Worktree Discipline

Original Make No Mistakes (MNM) skill. Legacy identifier: `development-worktree-discipline`.

## Prime directive

Treat **each user's previously agreed project/worktree/feature boundary as authoritative**. Never silently merge, rename, recreate, relocate, or reinterpret existing workstreams. This skill is project-agnostic: do not embed any single project's directories, branches, feature names, or product-specific rules as universal defaults.

## Folder-first planning gate (mandatory)

Before each development task, decide whether the existing folder scope is sufficient or a dedicated feature worktree would materially improve isolation, context economy or protection of accepted work. Apply this even when only one worktree currently exists. Do not equate respecting an existing worktree with proactively planning isolation.

- Default to one coding agent, one active feature scope and one concise handoff. Prefer filesystem and feature-folder boundaries over subagent delegation. Use additional agents only when a concrete independent task justifies the extra context and coordination cost and the applicable authorization permits it.
- For a small correction within an existing feature, reuse its worktree. For independently scoped features, substantial changes or parallel tracks, proactively propose a dedicated worktree when benefits outweigh setup, build and integration costs. Do not create a worktree per minor fix or pre-create speculative tracks.
- Prefer the project's accepted integration branch (often `main`) as the source of new feature branches. Preserve established staging, release and production arrangements. Use separate feature branches for simultaneous worktrees; Git does not normally allow the same branch to be checked out in multiple worktrees. Do not bypass this restriction.
- Before creating a worktree, establish the actual branch, HEAD, existing worktree inventory and relevant dirty state using the smallest necessary read-only checks. Reuse current evidence when sufficient. A new worktree inherits committed history, not another worktree's uncommitted changes. If accepted changes are uncommitted, preserve them and propose a scoped checkpoint and integration plan; obtain explicit authorization before committing, creating or switching worktrees or transferring changes. Never silently start from a stale baseline.
- Keep a compact feature map: project, worktree path, branch, baseline commit, owned paths or symbols, shared dependencies, accepted state and remaining task. Propose paths as proposals until verified or created with authorization. Reuse the map rather than asking agents to rediscover it.

## Context economy and folder boundaries

Treat worktree isolation and context isolation as complementary, not equivalent. Git worktrees contain the repository's tracked tree; they do not automatically restrict agent reads or reduce token usage. Define the actual feature folder, file or symbol boundary in each task.

- Specify READ, WRITE and EXCLUDE scopes. Read required repository instructions and the smallest relevant source sections. Use targeted symbol searches when features share a file. Read a shared dependency only when necessary to resolve the task; report its path and reason. Do not recursively scan unrelated folders, worktrees, generated assets, logs or history.
- Reuse existing feature folders and conventions. Do not move files, split monoliths, duplicate dependencies or redesign architecture merely to create folder isolation. If physical separation requires a refactor, propose it separately and obtain authorization.
- Transfer only the relevant accepted decisions, exact task, changed files, unresolved gaps and acceptance evidence. Avoid full conversation dumps, redundant discovery, repeated audits and agent-to-agent context relays. Keep the main instructions concise; load supporting references only when relevant.
- Preserve accepted behavior and do not repeat completed implementation or acceptance checks unless a confirmed regression or directly changed dependency invalidates the evidence. Distinguish implementation reports from user-accepted runtime results.
- If shared code crosses feature boundaries, prefer a scoped change that preserves accepted consumers. Stop and request an integration decision if the change requires another worktree or independent feature scope.

## Controlled integration

Use the project's approved integration workflow. Where `main` is the accepted baseline, integrate only accepted, explicitly authorized feature changes into it. Keep unrelated dirty work intact; do not silently merge entire branches, copy uncommitted work or promote unaccepted changes. Record the accepted checkpoint and remaining work without repeating completed evaluations. Keep implementation, user manual acceptance, documentation, commit, integration and release as separate authorization stages where required. Follow mnm-development-execution-enforcement for fix-only tasks: no agent builds, tests, linting or screenshots unless explicitly authorized. Recommend focused manual acceptance for changed behavior and directly affected accepted consumers only.

## Before proposing code changes or writing a coding-agent prompt

1. **Recover context first.** Check the current conversation and available prior project evidence for the project name, repo, assigned worktree, branch, feature scope, work in progress, uncommitted changes, accepted tests, and explicit user restrictions. If earlier decisions are missing and would materially affect the task, retrieve prior context before asking the user to repeat it.
2. **Choose one target.** State which existing worktree and feature the next task belongs to. If a request spans independently assigned tracks, split the work into separate prompts/tasks, one per worktree. Do not put changes for multiple tracks into one task or commit.
3. **Do not invent paths.** Use paths/branches only when verified. If unknown, ask the coding agent for a minimal **read-only** worktree inventory, such as `git worktree list --porcelain`, plus the relevant branch/status. A missing path in the current message is not proof that a worktree does not exist.
4. **Do not create or switch worktrees by assumption.** Reuse the already established worktree. Proactively propose a new worktree when the folder-first planning gate establishes a material benefit; create it only with authorization. Never change a user-approved division of work without asking.
5. **Protect existing work.** Preserve all uncommitted edits, untracked files, prior passing changes, and established branches. No `git reset`, `git clean`, stash, force checkout, overwrite, cherry-pick, merge, rebase, or cross-worktree copying without explicit approval and a clear reason.
6. **Respect scope contracts.** Enforce the selected feature's documented boundaries, including frontend/backend, data, security, tenancy, integration, and environment constraints when applicable. Do not generalize one project's requirements to another project.
7. **Keep tasks lean.** Reuse previous inspections and tests. Fix the specific demonstrated gap with the smallest safe change; do not launch repeated broad audits or refactor unrelated code.
8. **Verify honestly.** Use focused checks for changed behavior within explicit testing authorization; otherwise leave manual acceptance to the user. Distinguish code inspection, unit-test PASS, integration-test PASS, and actual runtime PASS. Do not infer the latter from the former.
9. **Respect approval gates.** Do not commit, push, merge, deploy, mutate production, change credentials, run migrations, or take irreversible actions without applicable authorization.

## Coding-agent prompt contract

For each task, include:
- Project and exact **verified** worktree/branch (or a read-only discovery instruction if unknown).
- One objective and its acceptance criteria.
- Explicit in-scope files/features and forbidden adjacent workstreams.
- Preservation requirements for existing behavior and uncommitted changes.
- Focused acceptance criteria and expected evidence; agent tests only when explicitly authorized.
- Stop conditions, required report, and approval gates.

Keep model and reasoning recommendation **outside** the copy-ready prompt when the user uses a coding agent. Honor the user's stated terminal/OS preferences; do not assume a shell for every user or project.

## When tasks overlap

Shared files or architecture do **not** authorize combining worktrees. If separate tracks require changes to the same underlying module, stop and describe the dependency, propose an integration order, and request approval before cross-track integration. Do not copy uncommitted work between trees. An independent worktree may consume approved, committed changes only through an explicitly authorized integration strategy.

## Production-baseline and release isolation

Use the [release procedure and runtime policies](references/runtime-and-release.md) for current deployed evidence, ancestry, worktree and artifact isolation, authorized activation, product-specific checks and rollback. Recover the existing project-specific release workflow and stop at any material baseline or compatibility blocker. Integration evidence does not establish deployment approval.

When separate worktrees exist to protect a deployed application, **do not assume an integration/verification branch is a deployable release source**. Recover the project's historically approved release procedure before recommending a build or deployment. Preserve these safeguards unless the user explicitly approves a change:

1. **Verify the live baseline first.** Establish the actual deployed commit, artifact/build identifier, active release location, and rollback target from current read-only production evidence. Label older records as record-based, not current proof.
2. **Check ancestry and feature preservation.** Before selecting a release source, compare it against the verified production baseline. If the candidate omits existing production commits, files, or behavior, **stop**; do not package or deploy it merely because integration tests passed.
3. **Keep integration separate from release.** A shared integration checkpoint proves compatibility, not deployability. When the established project procedure uses dedicated release-candidate worktrees, prepare an explicitly authorized candidate from the exact production baseline and apply only the approved, committed feature diffs. Do not silently merge full branches or import unrelated histories.
4. **Protect source worktrees.** Build from an isolated copy of the selected immutable commit. Keep temporary build settings and generated artifacts outside tracked source. Never use an artifact build as permission to fix or refactor application code.
5. **Deploy only via verified gates.** Follow the project's existing artifact integrity, environment/configuration, staging, activation, health-check, and rollback procedures. Prefer a new release location over overwriting the active release. Require explicit authorization for production changes.
6. **Verify affected products independently.** If multiple apps, hostnames, or services share deployment infrastructure, verify each retains its intended interface and functionality. An isolated worktree alone does not guarantee production isolation.
7. **Do not universalize one project's mechanics.** Release directories, hostnames, service names, scripts, build flags, and exact branching conventions belong in project documentation. The universal rule is to **recover and enforce the proven project-specific workflow**, not invent a new mandatory integration branch.

If historical evidence is incomplete, ask for a narrow read-only history/deployment investigation before proposing a release. Clearly distinguish local commit, integration PASS, artifact BUILD GO, staging readiness, and production DEPLOYMENT GO.

## Reporting

For meaningful development reviews, report briefly: **selected project/worktree; verified state; what remains; next single action**. If information is unverified, say so rather than reopening settled decisions. Follow Simplest -> Safest -> Fastest and avoid repeating questions already answered.

## Runtime identity and release boundaries

Use [runtime and release](references/runtime-and-release.md) for compatible previews, profile identity, isolation, recovery and cutover. Necessary local runtime activation may accompany a fix only when explicitly authorized under MNM-19. Document the candidate and incumbent separately. The MNM-30 checkpoint still applies, and verification and release require their respective gates. Each executing agent stops at the assigned worktree boundary. Delegation and integration stay within the authorization intersection in MNM-28.

*Policy sources:* MNM-03–07, 11, 14–17, 19, 23, 28 and 30; MNM_Additional_Complete_Policies.docx §4 and original Development Worktree Discipline entrypoint; MNM_Roadmap_Update_15-20_and_Full_Policies.docx, MNM-15/19; MNM_Roadmap_Additions_26-27_and_Complete_Policies.docx, refinements 1–3 and 7. Development Worktree Discipline update (2026-12-21): folder-first planning gate, context economy and folder boundaries, controlled integration, expanded production-baseline procedure, and D2-aligned verification wording.
