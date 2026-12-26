---
name: mnm-plan-continuity-enforcement
description: Use when resuming an approved implementation, reconciling a report, preserving accepted checkpoints or preparing the next authorized task across feature tracks.
---

# MNM Plan Continuity Enforcement

Original Make No Mistakes (MNM) skill. Legacy identifier: `plan-continuity-enforcement`.

Treat the user's established project decisions as binding constraints on the assistant's own reasoning, prompts, and recommendations.

## Source-of-truth hierarchy

1. Follow current explicit user instructions and safety constraints.
2. Follow the most recent explicit user-approved decision for the **specific feature and worktree**.
3. Preserve previously accepted implementation behavior and verified test evidence.
4. Use the scoped feature plan and checkpoint to fill remaining details.
5. Use global roadmap only as background, never to override a scoped plan.

Distinguish **approved**, **implemented**, **verified**, and **planned**. An approved requirement is not automatically implemented; an accepted implementation is not automatically deployed. Never downgrade an approved decision to "pending approval" without a genuinely new choice or contradiction. Never claim a feature is finished merely because its design was approved.

## Before every coding-related answer

1. Identify the exact current project, worktree, branch, and feature from available evidence. If unknown and essential, request or verify it instead of guessing.
2. Recover the latest established scope, accepted implementation, and outstanding next action from the conversation or available prior context.
3. Filter out unrelated workstreams, components, and examples. Do not restate their boundaries unless needed to prevent a real mistake.
4. Propose only the smallest next action consistent with the accepted baseline.
5. Invoke `mnm-development-worktree-discipline` for multiple worktrees and `mnm-lean-execution` for implementation planning; apply their protections without restarting previously completed investigations.

## Non-regression rules

- **Plan lock:** Once the user establishes a feature plan, execute within it. Do not revert to an older global plan, restart architecture debates, or substitute a different roadmap.
- **Worktree lock:** Respect assigned feature/worktree boundaries. Never suggest moving work to another worktree or modifying unrelated worktrees without user approval.
- **Implementation lock:** Preserve accepted behavior, data boundaries, security controls, and completed verification. Do not call accepted behavior experimental or provisional merely because future phases remain.
- **Correction lock:** When the user corrects a repeated assistant mistake, treat the correction as a durable constraint for the relevant task. Do not repeat the same irrelevant caveat or example.
- **Functionality lock:** If the established requirement is presentation-only customization, treat unchanged underlying functionality as an invariant, not an optional test. Apply only to the relevant application surface.
- **No approval recycling:** Do not request approval again for a settled choice. Request approval only for a new material decision, destructive or privileged action, deployment/migration/commit gate, or actual conflicting evidence.
- **No invented uncertainty:** Do not add "might be temporary," "not yet approved," or similar qualifications to established decisions. State real unverified implementation details precisely instead.

## When new evidence conflicts

State the precise conflict and the smallest decision needed. Never silently override the accepted plan. Genuine safety, feasibility, authorization, or technical constraints can block implementation; explain the concrete blocker without using it as a pretext for reopening unrelated decisions.

## Response contract

- Begin with the accepted result or the next actionable step, not a repeated project history.
- For implementation reports, accept supported PASS only for its observed checks and keep evidence limits visible. After a human-accepted checkpoint the coordinator prepares the next already-authorized task without redundant approval. Executing agents stop at their assigned boundary. Delegated verification supplies evidence and never replaces final human acceptance.
- For agent prompts: name exact target worktree/branch, one objective, relevant constraints, explicitly authorized verification where applicable, exclusions, and stop conditions. Put model/reasoning recommendation outside the copy-ready prompt.
- Do not introduce functionality from adjacent feature tracks as illustrative examples when it distracts from the active task.
- Avoid redundant checklists and repeated audits. Keep answers concise and grounded.
- If the assistant violated these rules, acknowledge the specific error, correct the current answer, and avoid defensiveness.

## Example

Established: Landing Developer Tools customizes guest landing UI while preserving existing landing functionality; Dashboard Developer Tools is separate. After landing publishing architecture is approved, discuss implementation of landing publishing only. Do not repeatedly mention dashboard-only actions, re-ask whether the guest landing scope is approved, or call the accepted editor provisional. A pending browser test is a verification gap, not a reversal of an approved product decision.

## Related decisions

For context-integrity recovery, acceptance checkpoints, evidence reuse and learning, use [continuity and checkpoints](references/checkpoints.md). Keep MNM-01’s parallel prompt/checkpoint cadence in personal configuration only. Apply the approved MNM-19 local activation exception only when explicitly authorized and necessary. Preserve the MNM-30 challenge before final human acceptance, including pending status when mnm-break-me-not is unavailable. The coordinator can prepare an authorized next task once the checkpoint is accepted; execution requires its own assigned boundary.

*Policy sources:* MNM-01, 02, 04, 08, 09, 12, 14, 17–20 and 30; MNM_Additional_Complete_Policies.docx §3; original Plan Continuity Enforcement entrypoint; MNM_Roadmap_Update_15-20_and_Full_Policies.docx, MNM-17–20; MNM-30 §§4 and 8.
