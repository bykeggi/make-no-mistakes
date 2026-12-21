# Reusable QA documentation templates

Use consistent IDs and evidence references. Maintain the register as the source of truth; derive technical and client reports from it. Store documents and evidence outside the inspected repository. Scale sections to scope; never fill placeholders with invented data. The final report assumes a nontechnical recipient.

## Recipient-first adaptation
Inspect supplied report samples and screenshots before writing; match their approved style and information density while retaining evidence, scope and the mandatory final-report legend. For short status updates or individual findings, use only the fields needed for the recipient's decision. Lead with the specific user-facing issue and practical consequence, then evidence and cause confidence. Avoid generic self-promotion and repeated summaries. If a reference cannot be inspected, disclose that limitation. Before delivery compare the actual draft against the reference and recipient needs; correct material gaps without inventing evidence or claiming measured reader reactions.

## 01 - QA Investigation Register
Application / QA specialist / period and timezone / environment and revision / authorized scope / methodology / status.

### Objective
[What is being investigated and why; expected behavior source.]

### Coverage
| Test ID | Workflow/check | Conditions | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|---|
| TC-001 | [check] | [conditions] | [expected] | [actual] | NOT TESTED | [ID] |

### Findings register
| Finding ID | Plain-language observation | Severity | Defect status | Cause status | Evidence | Next check |
|---|---|---|---|---|---|---|
| [ID] | [observation] | [pending] | Observed | Undetermined | [ID] | [check] |

### Individual record (repeat)
- ID, feature, expected and actual behavior, exact reproduction steps.
- Conditions: browser/version, OS, physical/emulated device/profile, network, session, cold/warm, data size, revision and time as relevant.
- Measurements: start/end definition, units, sample count, results, target and source if applicable.
- Evidence IDs, user observations, AI guidance, manual verification, severity rationale, cause hypothesis/confidence and next check.
- Outstanding checks, blockers and limitations.

## 02 - Technical Investigation Report
Application / authorized scope / repository and revision / read-only mode / boundary verification status.

1. Objective and manual findings table (ID, behavior, runtime evidence, status).
2. Per finding: observed symptom, technical cause and confidence, source path/symbol/lines, evidence linking source to runtime, unresolved questions.
3. Supplementary candidates table (ID, potential issue, source evidence, proposed manual check, verification result).
4. Human verification results, including rejected or unconfirmed candidates.
5. Boundaries and limitations: no code/database changes, automated agent testing, fixes or deployment; disclose actual access/verification gaps.
6. Conclusion: confirmed causes and remaining unknowns. Investigation only.

## 03 - Final QA Assessment Report
Application / assessment type / prepared by / date / environment and version / report version.

### 1. Executive summary
Overall assessment, key verified findings, observed business impact, potential impact clearly qualified, current status. Include verified strengths where relevant; never conceal defects.

### 2. Report legend and terminology (mandatory)
Insert relevant severity, test result, verification status, cause confidence, abbreviations, units, identifiers and technical definitions from legend.md. Add terms specific to this report. Explain terms at first use as well; do not include unused glossary entries. Use text labels, not color alone.

### 3. Findings overview
Confirmed issue counts by severity (reconcile with details); separate unconfirmed candidates. Table: ID, plain-language title, affected area, severity, status.

### 4. Detailed findings (repeat)
**[ID] - [Plain-language title]**
Severity and rationale / affected workflow / defect status / cause status.
- What happens? [Observed behavior.]
- What should happen? [Expected behavior and basis.]
- Why does it matter? [Observed impact; distinguish potential consequences.]
- What is causing it? [Plain-language confirmed or suspected cause, or unknown.]
- How to reproduce? [Numbered actions and necessary conditions.]
- Supporting evidence: [IDs, measurements, units, sample count, relevant target and source, annotated screenshots/recording references.]
- Technical details for developers: [Precise diagnostics, source references and confidence.]

### 5. Testing scope and coverage
Table of applicable functional, performance, visual, usability, compatibility or AI-output checks; results and gaps. Do not imply full coverage.

### 6. Methodology
Human-performed manual QA, AI-guided coverage and evidence interpretation, read-only agent analysis if actually performed, human verification of supplementary findings. Describe actual execution, not planned methods.

### 7. Testing environment
Environment/revision, OS/browser versions, physical or emulated device profiles, network, data conditions, period/timezone.

### 8. Limitations
Untested/blocked areas, unavailable evidence, unresolved causes and scope restrictions.

### 9. Conclusion
Verified assessment and areas requiring attention. Investigation ends with findings and causes; no fixes or post-fix verification. No invented business outcomes.

### Appendix A - Evidence index
| Evidence ID | Description | Finding ID | Location |
|---|---|---|---|
| EV-001 | [artifact] | [ID] | [authorized reference] |

### Appendix B - Extended technical references (if needed)
Keep specialist details accessible without burdening the main report.

## Evidence handling
Use stable IDs and descriptive filenames, e.g. PERF-001-network.har. Caption evidence with what it establishes and its limitations. Redact tokens, cookies, headers, personal records and confidential code before sharing. Suggested folders: 01-Investigation, 02-Technical, 03-Final-Report, 04-Evidence (Screenshots, Recordings, Network-Traces, Performance-Traces, Source-References). Do not publish private reports or evidence for SEO. Verify accessible links only when authorized.

## Documentation depth, attribution and confidentiality
- Collaborative review: concise findings, practical implications and recommended direction; avoid exhaustive remediation plans.
- Formal assessment: retain structured findings, reproduction conditions, severity, evidence, technical details, verification status and mandatory legend.
- Portfolio case study: document actual methodology, analytical judgment, evidence interpretation, findings, limitations and accountability in greater depth without inventing tests or outcomes. Reuse stable IDs across outputs.
- Define the named reviewer and AI assistance in the formal report legend when applicable. Use neutral evidence-led wording; first person is appropriate for firsthand experience and individual judgment.
- Separate permission to test from permission to publish. Obtain publication approval or anonymize before external sharing; redact personal information, credentials, account identifiers and confidential implementation details. Preserve accurate engagement type, scope and authorship.
- Distinguish internal drafting revisions from formally issued versions; use the agreed initial issue number for the first issued report. Do not claim fixes, readiness or completed tests without evidence.
