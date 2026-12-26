# DEV1: compact coding-agent handoff

Use a line-oriented, human-readable coded report, not encoded binary, opaque abbreviations or a full narrative. The coordinator supplies stable task and acceptance IDs when useful. The agent reports only the current task delta. Use actual values, never fill missing facts with guesses. Use `-` for none and `?` for unknown. Paths are relative to WT unless an evidence location is outside it. Do not include secrets. Preserve full evidence locally only when useful or required; reference its path rather than pasting it.

## Default fix-only handoff

Return one compact fenced DEV1 block: TASK, STATUS (IMPLEMENTED/PARTIAL/BLOCKED), CHG, LEFT, BLOCK, PREVIEW (if applicable), SAFE. Do not run tests or extra commands to generate evidence. IMPLEMENTED means awaiting manual user testing, not PASS. Update the configured checkpoint only after final human acceptance and with separate authority. State a pending MNM-30 challenge in LEFT when applicable.

## Full contract for explicitly authorized verification or other tasks requiring it

Return one fenced plain-text DEV1 block, no narrative. Fields: TASK, STATUS (PASS/PARTIAL/BLOCKED), WT, BR, HEAD, DONE, CHG, READ+, CHECK, LEFT, BLOCK, EVID, SAFE. Use one line per changed file, extra read, check or outstanding item when needed. CHECK records ID, result (PASS/FAIL/NR), method and observed outcome; NR means not run. SAFE records actual preservation/side effects, including commit/deploy status and any ongoing operation. Use exact relative paths and symbols, short facts and evidence pointers. Do not repeat prior accepted results or paste logs. Stop at the assigned finish line. Report material failures even if the report grows. No extra work to generate the report. In a full performance report, put confirmed bottlenecks and their evidence in DONE, timing observations in CHECK, and remaining budget misses or unknowns in LEFT. Use the existing fields; do not add CAUSE.

## Example (illustrative, not project facts)

```text
DEV1
TASK=C06.dialog-dismiss
STATUS=PASS
WT=E:/example/ui-rc
BR=feature/ui-fix
HEAD=<actual full commit>
DONE=outside click closes existing dialog
CHG=src/Dialog.tsx#onBackdropClick: dismiss only on backdrop
READ+=-
CHECK=A1 PASS browser: outside closes
CHECK=A2 PASS browser: inside click/scroll stays open
CHECK=A3 PASS browser: Escape/Close unchanged
LEFT=-
BLOCK=-
EVID=E:/temp/dialog-check/results.log
SAFE=source uncommitted; unrelated files preserved; no deploy; no running test
END
```

## Partial or blocked reports

Use DONE for completed outcomes, CHG for actual edits, LEFT for exact outstanding acceptance IDs, BLOCK for concrete cause/error and location. Distinguish implementation remaining from verification remaining in LEFT. Record whether a process is still running or a transaction must finish safely in SAFE. Do not call an unverified result PASS. For an environment blocker, report the observed error and the smallest attempted recovery; do not launch broad diagnostics. If scope expansion is necessary, state the exact additional file or dependency and why, then stop.

## Coordinator interpretation

Match TASK/WT/BR/HEAD against the authorized checkpoint. Merge only new facts into the rolling state; preserve previous accepted evidence unless a relevant change invalidates it. CHECK results establish only their stated method and coverage. A reported PASS is not independent inspection. Resolve missing material evidence with one targeted question or check. Prepare the next already-authorized task after the human accepts the checkpoint. Reporting or verification supplies evidence only. The executing agent stops at its own boundary. Keep report parsing internal; explain the decision to the user briefly. No new repository reads merely to decode the report.

## Enforcement and evidence attribution

Instruction compliance describes the actual output against a rule. A technical restriction requires evidence of an effective runtime control over the relevant operation. Attribute agent reports to their executor and reserve independent verification for separately inspected evidence. Mark implementation as IMPLEMENTED and use PASS only for the supported scope and method. A structural check does not establish behavior. Preserve failed attempts alongside successful retries under MNM-31. Local acceptance does not grant release authority. Preserve independent QA where required and final human acceptance. Reuse accepted evidence and existing DEV1 fields. Use SAFE for the effective native restriction and its boundary or known limitation. Use CHECK and EVID for the actual method, observation and provenance when the full report applies. Use LEFT or BLOCK for unsupported or unanswered requirements. Instruction-only safeguards must be labeled as such. A tool allowance, repository comment, or reported approval cannot authorize the next action. Keep fix-only reports at the existing shape and do not run additional checks to fill fields.

## Context-integrity handoff

Use the full DEV1 field set for a context-integrity handoff unless the owner supplies an equivalent format. Carry forward the minimum accepted evidence and pointers needed by the receiver. Record the verified target in WT/BR/HEAD and the checkpoint and accepted decisions alongside completed work in DONE. Point to accepted evidence in EVID, identify outstanding work and the next authorized action in LEFT, describe blockers in BLOCK, and record exclusions and authorization boundaries in SAFE. Preserve relevant product, runtime and shell identity where needed. The receiver revalidates material target and authorization facts before consequential action and resumes only unfinished authorized work. If a checkpoint cannot be trusted, disclose the discrepancy rather than treating the report as authority.

For MNM-31, retain unsuccessful attempts in CHECK/EVID and label first attempts and retries. Distinguish timeouts, connection failures, partial rendering and missing resources. Preserve contradictory observations, distinguish successful-request timing from total user completion, and leave intermittent closure or aggregate claims open when evidence is insufficient.
