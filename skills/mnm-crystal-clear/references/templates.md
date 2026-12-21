# Document patterns
Use only applicable fields. These are adaptable patterns, not mandatory headings for every document.

## QA defect report
- Title: feature + observable failure + affected condition if known. One distinct defect per report.
- Summary and impact: what the user cannot do or what goes wrong; do not claim all users are affected without evidence.
- Status: reported, reproduced, under investigation, fix implemented, verified, or closed as appropriate. Distinguish these states.
- Environment: product/page or URL, build, device, OS, browser/engine and version, account role and configuration when relevant and known. Distinguish emulated and physical devices.
- Preconditions and test data: known starting state and exact safe inputs.
- Reproduction: ordered actions with exact control labels and observable behavior. Keep comparison tests separate if they do not reproduce the defect. Include observed frequency if measured; otherwise label intermittent or unknown as supported.
- Expected: observable correct result and requirement source if material.
- Actual: observable result, exact error and relevant values. Keep suspected causes separate.
- Evidence: screenshot, recording, log or test result with relevant timestamp or location when available. Protect sensitive data.
- Severity/priority: use established definitions and evidence; distinguish impact from scheduling priority. Do not invent ratings.
- Root cause, workaround, fix, verification: include only when relevant and supported; distinguish proposed from implemented and tested. State regression scope and remaining gaps.

Illustrative example (fictional):
Title: Discount button does not respond on emulated mobile browser
Summary: Shoppers in the tested mobile environment cannot apply a valid discount code. Desktop comparison passed.
Environment: Checkout test site; Playwright WebKit, emulated iPhone 13. Physical iPhone not tested.
Steps: Open checkout with a $100 item in the cart; enter SAVE10; tap Apply Coupon.
Expected: Total changes to $90. Actual: Total stays $100 and no confirmation appears.
Status: Reproduced in the stated environment; cause not confirmed.
Technical details: Add only verified diagnostics and evidence references.

## QA test or release report
Lead with release recommendation or test status, clearly separating recommendation from approval. Include tested build/environment, scope, results with denominators, material defects and user impact, untested areas, evidence, and next action. Do not infer complete quality from passing selected tests.

## Incident or root cause report
Summary/current status; affected service and measured impact; relevant timeline with time zone; confirmed cause or investigation status; mitigation and resolution; verification; remaining risk; preventive actions with assigned owners/dates if known. Use blameless language. Distinguish restoration from prevention.

## SOP, user guide or handover
Purpose and audience; prerequisites/access; ordered actions with exact UI labels; expected completion; exceptions and recovery/escalation; owner or contact when established. For handovers include current state, outstanding tasks, dependencies and authoritative locations. Never expose credentials.

## Project, business or stakeholder report
Main outcome or decision; relevant period and scope; progress and evidence; impact; blockers or risks; next actions and accountable owners/dates if established. Use a concise comparison table when it helps. Keep raw technical logs outside the main narrative.

## Evaluation or audit
Scope and criteria; verdict; material findings and evidence; impact; minimum corrective actions; limitations and unverified items. Separate observed compliance from execution and acceptance. Preserve successful sections and avoid unnecessary review loops.
