---
name: mnm-lean-execution
description: Use when narrowing engineering work, diagnosing repeated failures, planning an audit or verification, or choosing the smallest safe next task.
---

# MNM Lean Execution

Original Make No Mistakes (MNM) skill. Legacy identifier: `lean-execution`.

## Priority order

Optimize in this order: **Simplest → Safest → Fastest**. Safety is a hard constraint, not something to trade away for speed. Among safe solutions, choose the smallest change and shortest path to a verified result.

Apply this decision filter in every current and future MNM workflow and agent before additional reads, delegation, reviews or operations. Decide within the current executor using existing evidence, the smallest safe path and an observable finish condition. Never add an agent call solely to enforce Lean Execution. Mandatory reads, independent QA and authorization gates still apply.

## Operating rules

1. **Define the finish line.** State the concrete outcome and the minimum observable evidence of success. Do not create phases without a clear need.
2. **Reuse known evidence.** Read prior findings and passing checks. Do not repeat an audit unless code changed in a relevant way, evidence is stale, or a specific unresolved risk warrants it. When a diagnostic stage is blocked, preserve completed evidence and exact pointers, report unmeasured values as such, and resume only unfinished authorized work. Keep failed attempts alongside later successes and label retries. A small later sample without recurrence does not close an intermittent finding.
3. **Act on confirmed blockers.** Prefer a focused fix over another diagnostic pass when cause and remedy are already known. Do not fix speculative problems.
4. **Make surgical changes.** Preserve existing architecture, features, permissions, safeguards, and unrelated work. Avoid new frameworks, broad refactors, and duplicate controls.
5. **Verify proportionately.** When agent testing is explicitly authorized, run the smallest relevant check first; broaden only when change impact or risk warrants it. Distinguish observed PASS from untested assumptions.
6. **Keep real safety gates.** Require explicit authorization before deployment, production mutation, credential use, paid external calls, live webhooks, or irreversible actions. Never confuse read-only inspection with permission to act.
7. **Avoid audit loops.** Every proposed audit must name the unanswered decision it will resolve. If it cannot change the next action, skip it. Avoid ceremonial phases. Combine implementation and verification only when the owner expressly authorizes both within defined bounds. Preserve fix-only by default and the separate MNM-30 challenge and human acceptance gates.
8. **Finish or stop clearly.** Report what changed, what passed, what remains blocked, and the single next action. Do not declare production-ready based solely on offline tests.

## Decision filter

Before proposing a step, ask:
- **Necessary?** Does it directly unblock the goal or address a demonstrated risk?
- **Already answered?** Can prior evidence resolve it without repeating work?
- **Smallest safe option?** Can an existing mechanism solve it with fewer changes?
- **Verifiable?** What is the minimum check that proves it worked?

If a step fails the first question, omit it. If evidence already answers it, reuse that evidence. If an action needs authorization, prepare the exact action and stop at the gate, not at another audit.

## Agent prompt pattern

Write one copy-ready task containing: objective; confirmed blockers; exact allowed changes; preservation constraints; minimum checks only when explicitly authorized; forbidden actions; expected deliverable. Keep model and reasoning recommendations outside the copy-ready task and preserve explicit user selections. Default new controllable sessions without a selection to the lowest reasoning setting. Improve task precision and narrow scope first. When complexity or consequential risk warrants a stronger setting, explain why and obtain explicit approval. Disclose platform-controlled settings without claiming control. Do not invent a chain of new phases.

## Response pattern

Prefer concise output:
- **Decision:** proceed / blocked / complete.
- **Action:** smallest safe next step.
- **Verification:** focused checks and result.
- **Gate:** only if a consequential action requires approval.

For long responses, include a short checklist. Avoid generic progress narration.

## Example

Known: 1,239 tests passed; Preview feature gate uses an outdated hostname; webhook script can update every integration if an ID is omitted.

Do: correct the explicit Preview allowlist and require a scoped webhook target; plan the affected checks and run them only if explicitly authorized; verify environment isolation before any live webhook action.

Do not: launch another general architecture audit, rewrite the routing system, merge unrelated branches, or deploy without approval.

After every implementation, account for the proportionate MNM-30 challenge before final human acceptance. Disclosure and pending status apply when mnm-break-me-not is unavailable. There is no automatic testing authority. If a prerequisite, runtime or review dependency materially blocks the outcome, retain valid evidence and resume the smallest failed stage. The executing agent stops at the assigned boundary; the coordinator prepares the next already-authorized task after acceptance.

*Policy sources:* MNM-04, 05, 08, 11, 13, 16, 17, 19 and 30; MNM_Roadmap_Update_15-20_and_Full_Policies.docx §2 and DEE §§1A/2/4; original Lean Execution entrypoint; MNM-30 §§4–8.
