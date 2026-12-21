# Coding-agent prompt contract

Use this structure selectively: omit irrelevant sections rather than padding. Precision means every instruction is actionable, not that every prompt is long.

Outside the code block: model, reasoning, speed, permissions and session, using the established preferences. Briefly explain an unusual escalation only when needed.

Inside the code block:

1. Task title and exact worktree, branch, expected HEAD (when verified), required shell.
2. Accepted baseline: only facts needed for this task, including passing checks that must not be repeated.
3. Objective: one concrete result.
4. Execution: READ exact files/symbols or narrowly scoped discovery, WRITE exact allowed files or feature boundary, EXCLUDE unrelated paths/worktrees; transfer known root cause and implementation facts; ordered actions only when order matters; reuse existing mechanisms; preserve required behavior. Do not invent paths or syntax.
5. Exclusions: relevant adjacent features, destructive operations, unauthorized commits, integrations, migrations, production writes and external transactions.
6. Verification: omit from fix-only prompts. Include only when explicitly requested by the user; scope to requested checks. Manual user testing is the default. Update the configured checkpoint only after final human acceptance and with separate authority. The executing agent stops at the assigned boundary. MNM-30 challenge planning follows implementation and grants no testing authority. Necessary local activation is allowed only under the explicit MNM-19 exception.
7. Report: use the minimal fix-only DEV1 handoff or, for explicitly authorized verification, the full contract from coded-report.md. Request only new facts.
8. Stop: finish at the defined result or report a concrete blocker. No autonomous next phase. End exactly with `Make no mistakes.`

## Example: explicitly authorized verification recovery

Known: implementation complete, 36 tests and TypeScript passed, local preview timed out. Do not assign a new implementation task or repeat the passing tests.

Prompt body (insert actual verified target and shell):

Resume the existing correction. Reuse the running local environment. Check the specified preview route and recover only its intended development server if necessary. Verify the changed UI interaction in Chromium. Preserve all source and local changes. Do not repeat passing tests or rebuild unless a confirmed blocker requires it. If an implementation defect is found, report its location and stop. Report PASS or BLOCKED, actual browser evidence and whether source changed. Do not commit or deploy.

Make no mistakes.

## Example: explicitly authorized verification after PARTIAL execution

Known: implementation complete; authenticated save and publish passed; only hydrated secondary navigation and rollback remain. Reuse the same isolated accounts, published version and running services. Use a routine verification model if capable. Verify only the outstanding navigation and rollback, including the required draft/history preservation. Do not repeat completed lifecycle tests. Stop on an actual code defect or environment blocker. Do not restart the correction or add a new audit.

## Example: targeted frontend correction

Known: existing dialog closes with Escape and Close; outside clicks do not dismiss it. Reuse the existing backdrop dismissal mechanism. Preserve inside-click and existing keyboard/focus behavior. Stop after implementation for manual user testing. Preserve appearance and backend contracts. No unrelated redesign, new dialog framework or backend changes. If the change is not frontend-only, stop and report the dependency.

## Example: critical lifecycle change

Known: a validated new source format renders correctly but cannot be persisted. Assign the smallest source lifecycle change to a capable model. Preserve existing revision-safe publication, tenant authorization and legacy source formats. Leave authenticated persistence and publication verification to the user unless agent testing is explicitly authorized; flag required security acceptance evidence. Reuse previously accepted rendering evidence except where the new persisted path changes behavior. If a schema change is necessary, stop at the migration approval gate. Do not bundle unrelated UI refinements or full release acceptance.

## Final prompt self-check

For each instruction, identify the explicit requirement, changed dependency or confirmed blocker it addresses. Remove anything without one. Check that the agent can start from transferred findings without rediscovering the architecture. Check that READ/WRITE/EXCLUDE and the coded report contract are explicit. Check that model selection is proportionate to the actual remaining work. Check that no agent testing is assigned without explicit authorization, and no documentation update precedes manual acceptance. Check that the task has an observable finish line and no unauthorized next action. A long prompt is not evidence of rigor; a short vague prompt is not evidence of efficiency.
