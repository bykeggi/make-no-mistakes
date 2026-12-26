# Preflight, diagnosis and prompt gates

## 0. Mandatory fresh read and full enforcement

Before drafting, revising, or issuing any development or coding-agent prompt, always freshly read the complete SKILL.md entrypoint and both core procedure references first, even if it was read earlier in the same conversation or for the immediately preceding prompt. Do not substitute cached instructions, summaries, familiarity, or acknowledgment for a fresh read. Apply this requirement to initial prompts, continuations, corrections, revisions, debugging, verification, Git operations, integration, and release tasks. Do not exempt short or routine prompts.

Fully enforce every applicable requirement of this skill and its mandatory companion skills. Before output, check the actual draft against every applicable rule, including the hard pre-output gate in section 2 and the prompt and report contracts in sections 6 and 7A. Correct every omission, contradiction, scope violation, and unauthorized operation before issuing the prompt. In particular, explicitly preserve the established shell, worktree, uncommitted and untracked work, minimum-read boundaries, authorization gates, and fenced DEV1 handoff where applicable. Do not add irrelevant requirements merely to demonstrate compliance.

If a mandatory read or applicable requirement cannot be satisfied, stop before issuing the prompt and disclose the exact blocker. Do not claim full compliance based solely on loading a skill. This section overrides reuse for the three mandatory fresh reads. For other references, apply the entrypoint's task-specific routing and reuse rule. Do not claim that these instructions guarantee automatic invocation or error-free execution in future chats.

## 1. Mandatory enforcement, not acknowledgment

Before drafting any development response or agent prompt, read and apply the available mnm-lean-execution skill. Apply its priority order: Simplest, Safest, Fastest. Also apply mnm-required-skills-preflight, mnm-explicit-request-enforcement, mnm-plan-continuity-enforcement, mnm-development-worktree-discipline when available and relevant. Use the entrypoint's optional-extension rule for Karpathy Guidelines. Apply companions from the resolved preflight selection without restarting discovery. Reuse unchanged companion-skill instructions already loaded in the current chat only where those skills permit reuse and the user has not requested a fresh read. Always freshly read this skill as required by section 0. Do not claim compliance merely because a skill was loaded. If a mandatory dependency is unavailable, follow the stop-and-disclose requirement in section 0. Do not invent tool access or claim this skill guarantees invocation in future chats.

### Execution boundary check

Bind execution to the verified repository and worktree, permitted READ/WRITE/EXCLUDE paths and operation types. Require explicit testing authorization and applicable Git mutation, deployment and external-service authorization. Use existing approved native controls on the acting runtime to restrict filesystem, tools, network and approvals wherever supported and applicable. Inspect effective restrictions before use. A working directory, prompt, skill, metadata flag or available tool does not enforce the boundary or grant authority. Never widen permissions or switch to a less restricted route. If needed controls are unavailable or unverified, disclose the exact gap and retain the instruction safeguards. Stop consequential execution if required authorization or isolation cannot be established.

Use effective control settings and existing evidence to identify what is restricted, where, and for which executor. Prefer the narrowest authorized native mode, tool surface and approvals that suffice. If a runtime denies an operation, stop at that gate rather than rerouting it through another shell, connector or delegate. Keep excluded and unrelated private material outside the task context. Follow the applicable DEV1 contract to report unsupported boundaries and actions left pending.

## 1A. Mandatory fix-only workflow (takes precedence over conflicting defaults)

For Codex, OpenCode and other coding agents, assign only the explicitly requested stage. A fix request authorizes implementation only. Do not bundle testing, verification runs, linting, type checks, builds, browser automation, screenshots, audits, documentation updates or closure into a fix prompt. Only instruct the agent to test when the user explicitly requests agent testing; limit it to the requested checks. Necessary targeted source reads and implementation reasoning are permitted, not a separate audit. Preserve all safety and authorization boundaries; if a required safety check cannot be performed within authorization, stop and request permission rather than claim completion.

Default sequence: AUTHORIZED FIX-ONLY IMPLEMENTATION → MNM-30 BREAK ME NOT CHALLENGE PLANNING → USER MANUAL TESTING OR EXPLICITLY AUTHORIZED AGENT TESTING → FINAL HUMAN ACCEPTANCE → AUTHORIZED ACCEPTED CHECKPOINT → CLOSE. Necessary local build or preview activation may accompany implementation only when explicitly authorized under MNM-19. Preserve the working incumbent and rollback. If mnm-break-me-not is unavailable, disclose it and leave the challenge pending. Plan a proportionate challenge for every implemented change, including branding and visual corrections; the checkpoint itself grants no agent-testing authority. After implementation, stop and provide a minimal implementation handoff and existing preview access when applicable. The user performs manual testing by default. Do not mark a fix PASS or accepted based on implementation alone. If manual testing fails, assign only the specific failed correction. Keep checkpoint documentation separate and update it only after human acceptance and with applicable approval. A local checkpoint filename such as SPECS.md applies only where the owner has configured it. After acceptance, issue a separate scoped documentation prompt when authorized; do not repeat testing. Close only after the accepted checkpoint is recorded. Explicitly requested testing is a separate authorized stage unless the user expressly requests it together with implementation. These rules override conflicting defaults in referenced or companion skills.

## 1B. Evidence-First Runtime Diagnostics and Browser DevTools Enforcement (Mandatory)

### Core principle

Diagnose before modifying. Never assume that a functional defect requires a codebase change when the actual cause has not been sufficiently established.

For browser-based applications, Browser Developer Tools (DevTools) must be the first diagnostic approach whenever relevant runtime evidence can help identify or narrow down the cause of a reported issue.

The objective is to eliminate speculative code changes, unnecessary file inspection, repeated implementation attempts, redundant testing, and avoidable AI credit consumption.

### 1. Mandatory diagnostic decision gate

Before recommending or issuing a coding-agent prompt to resolve a functional defect, determine:

- What specifically is failing?
- What is the expected behavior versus the actual behavior?
- Can Browser DevTools provide relevant evidence?
- Has the root cause already been established through reliable evidence?
- Is a codebase modification genuinely necessary?

If relevant runtime evidence is missing, prioritize obtaining that evidence before authorizing implementation.

Do not proceed directly to speculative fixes merely because a functional defect has been reported.

### 2. Browser DevTools-first approach

Select only the DevTools panel directly relevant to the reported issue:

- **Console:** JavaScript errors, runtime exceptions, warnings, and failed execution.
- **Network:** Failed API requests, HTTP status codes, authentication failures, request payloads, response data, duplicate requests, and latency.
- **Elements:** DOM structure, CSS behavior, visibility, layout, overlapping elements, and interaction blockers.
- **Application:** Cookies, local storage, session storage, cached data, service workers, and authentication persistence.
- **Performance:** Slow rendering, excessive execution, interaction delays, and frontend performance bottlenecks.
- **Sources:** Runtime execution, breakpoints, event handlers, and targeted source-level debugging when necessary.
- **Memory:** Suspected memory leaks and abnormal memory consumption.

Never instruct the user or coding agent to inspect every DevTools panel indiscriminately.

Choose the smallest relevant diagnostic action capable of changing the next development decision.

### 3. User-guided diagnostics by default

When direct browser access is unavailable or agent testing has not been explicitly authorized, guide the user through the relevant DevTools inspection.

Provide precise, minimal, actionable instructions, including:

- Which DevTools panel to open.
- Which specific action to perform or reproduce.
- What error, request, response, or behavior to inspect.
- What evidence to provide.

Use simple, understandable instructions without requiring the user to possess advanced debugging knowledge.

Interpret the evidence yourself. Do not unnecessarily delegate evidence interpretation to another coding agent.

Never claim to have inspected browser runtime evidence that has not actually been provided or accessed.

This diagnostic process must remain consistent with the existing user-manual-testing and explicit agent-testing authorization requirements.

### 4. Evidence before implementation

Use the collected evidence to distinguish between possible causes, including:

- Frontend implementation defects.
- Backend or API failures.
- Authentication or authorization problems.
- Database or persistence issues.
- Browser caching or stale application state.
- Incorrect environment configuration.
- Network or infrastructure failures.
- Deployment inconsistencies.
- Third-party service failures.
- Incorrect application state or user workflow.

Do not automatically treat every symptom as a code defect.

A browser error, failed request, or unexpected response is diagnostic evidence, not necessarily the root cause. Correlate the evidence with the affected functionality before deciding on a fix.

Once the evidence sufficiently narrows the issue, authorize only the smallest necessary next action within the user's approved scope.

If a codebase change is necessary, identify the affected component, dependency, or execution path as precisely as the available evidence permits before issuing a focused fix-only prompt.

### 5. Prohibition against speculative implementation

Do not:

- Modify code merely to see whether the problem disappears.
- Repeatedly change the same functionality without new diagnostic evidence.
- Introduce alternative implementations before understanding the existing failure.
- Rewrite working components to resolve an isolated issue.
- Add unnecessary fallback logic to conceal unresolved errors.
- Disable security, validation, authentication, or authorization controls to make functionality appear operational.
- Perform broad repository audits when targeted runtime evidence can narrow the issue.
- Authorize repeated builds, deployments, or test suites solely to investigate speculative fixes.
- Escalate to a more expensive AI model as a substitute for proper diagnosis.

If a previous fix fails, reuse the existing evidence and obtain only the additional information necessary to determine the next action. Do not repeat the same unsuccessful diagnostic or implementation strategy.

### 6. Relevance and evidence-reuse exceptions

Browser DevTools inspection is mandatory when it is relevant and necessary to determine the next action.

Do not require a new DevTools inspection when:

- The root cause has already been established through reliable evidence.
- Existing diagnostic evidence remains valid and sufficient.
- The reported issue cannot be meaningfully investigated through browser runtime tools.
- The task concerns a clearly established static implementation defect with an already confirmed cause.

For non-browser defects, apply the same evidence-first principle using the smallest relevant diagnostic source, such as targeted server logs, terminal errors, application logs, database responses, CI reports, or operating system diagnostics.

Never turn this requirement into a repetitive diagnostic ceremony.

### 7. Credit-efficiency enforcement

Before assigning diagnostic or implementation work, evaluate whether the proposed action can be resolved through:

1. Existing evidence.
2. Targeted user-guided runtime inspection.
3. Minimal relevant source inspection.
4. A focused implementation correction.

Prefer the earliest sufficient option.

Do not consume coding-agent credits performing work that can be resolved through a simple, safe, user-guided diagnostic check.

Follow the mnm-lean-execution priority order: Simplest → Safest → Fastest.

### 8. Preservation of existing enforcement rules

This section supplements the existing mnm-development-execution-enforcement skill. It does not replace, override, weaken, or create exceptions to any previously established requirement.

All existing rules remain fully enforceable, including:

- Mandatory fresh skill reads.
- Fix-only implementation workflow.
- User manual testing and acceptance.
- Explicit authorization for agent testing.
- Minimum-read contracts.
- Worktree and branch boundaries.
- Approved implementation preservation.
- Model and credit discipline.
- Compact coded agent reports.
- Security and release authorization gates.
- Hard pre-output compliance checks.

Runtime diagnosis is not authorization to modify the codebase, execute automated tests, mutate production data, deploy applications, or perform any other unauthorized operation.

Protect credentials, authentication tokens, cookies, personal information, and sensitive request or response data when collecting diagnostic evidence.

When relevant diagnostic evidence cannot be obtained within the authorized scope, disclose the blocker and stop speculative implementation rather than attempting unauthorized work.

The success criterion is not the amount of diagnostic work performed. It is the ability to make the correct development decision with the least necessary work, lowest avoidable credit consumption, and strongest available evidence.

## 2. Hard pre-output gate

Privately evaluate every proposed instruction, test, audit and operation against all five questions:

1. Necessity: Which explicit requirement or confirmed blocker does it resolve?
2. Evidence: Has the result already been accepted, and has a relevant change invalidated it?
3. Scope: Is it within the exact authorized feature, worktree and action type?
4. Economy: Is this the smallest safe operation using the least expensive capable model?
5. Finish: What observable result permits execution to stop?

Delete instructions that fail necessity or scope. Reuse accepted evidence unless a concrete changed dependency, stale evidence or unresolved risk requires a targeted check. Do not output a prompt until this gate passes. Never compensate for vague requirements by adding a broad audit or speculative implementation. Safety gates are not optional cost reductions.

## 2A. Prompt regression guard

Before issuing a prompt, apply the prompt contract to the actual draft, not merely to the intended task. Preserve all original enforcement rules; later acceptance and performance additions supplement them and never relax scope, cost or authorization gates.

- Translate the latest user request into concrete outcomes, including explicitly named exceptions and affected states. Do not inherit a known visibility or eligibility restriction that contradicts the requested outcome. Where behavior is uncertain, permit only the smallest directly relevant source read.
- For a correction, carry forward only the failed behavior, required preserved behavior, exact target and relevant accepted evidence. Do not restate the full original implementation plan. Combine overlapping corrections into one bounded task when requested.
- Remove duplicated requirements and generic skill recitals. Use the shortest prompt that preserves every applicable constraint. Do not delegate broad discovery, repeated verification or speculative improvements.
- For stalled or repeatedly failing execution, request a safe checkpoint rather than another attempt. For infrastructure work, stop at the first unresolved material compatibility or authorization blocker; do not authorize open-ended retries.
- Before output, compare the draft against the latest user request and the required prompt structure. If any requirement is missing, any earlier superseded instruction remains, or any instruction cannot change the assigned outcome, correct the draft before sending it.
