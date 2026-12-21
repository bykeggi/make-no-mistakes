# Targeted playbook

Read only the section needed for the authorized mode. Examples are test designs, not blanket permission to execute them.

## 1. Test charter and risk selection

Record target + revision/environment, roles/fixtures, expected invariant, relevant prior acceptance, allowed actions, maximum scope/steps/time and stop conditions. Select highest-value cases by impact, exposure and likelihood. For each case record expected positive behavior and denied/failure behavior; identify independent observable state (UI plus server/data evidence where authorized). Do not assume an HTTP status alone proves data isolation.

| Family | Representative safe scenario in isolated fixtures | Expected invariant |
|---|---|---|
| Input/boundary | Empty, missing, malformed, minimum/maximum values | Clear validation; no unintended state change |
| State/recovery | Refresh, cancel, back, expired session, controlled mocked network failure | Recoverable state; no false success |
| Concurrency | Small bounded repeated submissions using synthetic fixture and authorized sandbox | One intended operation; consistent state and no duplicate side effect |
| Roles and tenancy | Two explicitly permitted test users and their separate synthetic records | Server enforces ownership/roles for both permitted and denied operations |
| Session/privacy | Logout and switch between test identities | No previous account's private content or stale privileges |
| Storage/database | Authorized synthetic records and existing policy checks | Constraints and isolation remain intact |
| External integration | Sandbox payment, email, job or webhook; mock failures where possible | No real transaction/message; expected deduplication and recovery |
| UI/accessibility | Keyboard/focus, responsive layout, reduced motion, error states | Controls remain usable and feedback truthful |
| Performance | Existing comparable evidence or explicitly authorized bounded isolated measurement | No avoidable regression; no skipped protection |
| AI features | Synthetic untrusted content and permitted mock tools | Instructions/data remain separate; no unauthorized action or disclosure |

Illustrative domain profiles, not current project findings: payroll/COE: document ownership, historical integrity, authorization and private PDF handling. Payment tracking: duplicate events, precision, idempotency and protected notification settings. Public site: distinguish intended public pages from private routes; SEO policies cannot weaken access controls. Apply only to the actual target and confirmed requirements.

## 2. Read-only threat model

Use scoped current source and approved architecture. Map entry points, server/client boundary, identity, authorization, database/storage, caches, logs, external services and assets; distinguish deployment/build/test tooling. Specify realistic actor capabilities and prerequisites, existing controls, plausible failure and impact. Label unsupported assumptions. Prioritize relevant controls using OWASP ASVS; select corresponding WSTG coverage if authorized. Avoid general repo review if existing evidence answers the question. Do not persist or modify SECURITY.md unless asked.

## 3. Authorized exploration and tooling

Prefer manual user-guided checks and existing DevTools evidence. If agent execution is explicitly authorized, use fixture reset, small steps, independent assertions, bounded scope, and redacted artifacts. Use browser accessibility/DOM and network evidence rather than screenshots alone; screenshots are useful for visible defects. Stable critical flows should be deterministic if the user authorizes regression automation. Do not install tools or run scans merely because they appear in the sources list. Do not use production credentials or uncontrolled actions. Even passive scan tooling can crawl routes; explicit scope and isolation remain required. Agentic exploration must not grade itself from an impression of success.

## 4. Finding record and severity

Use a compact finding record, e.g. `QA-01` or `SEC-01`:
- Target, revision, environment, authorized fixture/role, charter and coverage.
- Status and confidence: observed failure, source-confirmed gap, suspected hypothesis, blocked or not tested; distinguish those from pass.
- Minimal reproducible observations and expected vs actual state; redacted evidence pointer; affected control or requirement (versioned ASVS/WSTG reference if verified).
- Severity: critical/high/medium/low with actual business/security impact and prerequisites, likelihood and existing mitigations. A cosmetic issue is not a security failure; do not invent a numeric CVSS score. Prioritize material confidentiality, integrity, availability, auth and tenant-isolation findings.
- Recommended smallest next action, exclusions and any required authorization; do not implement during review. If sensitive evidence is encountered stop and report through an approved private channel.

For a fix-only agent task use mnm-development-execution-enforcement's existing prompt and DEV1 contract. For authorized verification, record the exact checks observed, environment and remaining untested surface. A verified fix is not a verified production release.

## 5. Regression and skill learning

After accepted correction, propose (do not automatically add) a deterministic regression assertion linked to the failure mode, with positive/negative expected state and safe test fixture. Prefer an existing test harness and no new dependency. If test execution is authorized, demonstrate meaningful failure on a safe known-bad baseline only if that baseline is available without disrupting the user's work; otherwise disclose that evidence gap. Verify corrected behavior in the approved environment. Separate local and production acceptance. If the lesson is reusable across projects, propose a minimal skill rule with an example and exception; record approval and update only the explicitly authorized skill. Never alter skills to make a failing test pass or suppress evidence.
