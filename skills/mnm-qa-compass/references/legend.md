# Master report legend

Select only entries actually used in the report. Add project-specific jargon. Define abbreviations at first use and retain exact technical meaning. Text labels are mandatory even when colors are used.

## Severity
- Critical: essential operation unavailable or severe integrity/security consequences.
- High: significant workflow severely affected, application at least partially usable.
- Medium: noticeable disruption but task remains achievable without major disruption.
- Low: minor inconvenience or limited impact.
Assess frequency, affected users, workflow importance, workarounds and evidence; explain rationale. Do not assign severity by timing alone.

## Test outcomes
PASS: expected behavior observed under tested conditions. FAIL: expected behavior not met. PARTIAL: some requirements met, others not. BLOCKED: prerequisite or restriction prevents testing. NOT TESTED: not assessed. N/A: does not apply, with reason.

## Defect and cause status
Observed: personally encountered. Reproduced: repeated under documented conditions. Confirmed: sufficient evidence establishes defect. Suspected: candidate requiring verification. Not reproducible: could not repeat under tested conditions, not proof of absence. Undetermined: insufficient evidence. Record cause separately as confirmed, suspected or undetermined; confirmed defect does not imply confirmed cause.

## General terms
| Term | Plain-language meaning |
|---|---|
| QA (Quality Assurance) | Evaluating whether software meets expected quality requirements. |
| UI (User Interface) | What users see and interact with. |
| UX (User Experience) | How using the application feels, including ease, speed and reliability. |
| Defect | Behavior that does not meet an expected requirement. |
| Root cause | Underlying reason a problem occurs. |
| Reproduction | Repeating actions that cause a problem. |
| Frontend | Application portion users see and interact with. |
| Backend | Systems behind the application that process requests and information. |
| Database | Organized storage of application information. |
| API (Application Programming Interface) | Defined mechanism for software components to exchange information or request operations. |
| Codebase | Collection of source code making up an application. |
| Read-only investigation | Inspecting implementation without changing it. |
| AI-assisted QA | AI supports investigation and reporting while humans perform and validate tests. |
| Regression | Previously working behavior that has become faulty. |

## Performance terms
| Term | Meaning |
|---|---|
| Latency | Delay between action and response. |
| Bottleneck | Part of a process that limits its overall speed. |
| Rendering | Browser processing that displays content on screen. |
| Caching | Storing reusable information to speed later access. |
| Cold load | Load without relevant previously cached resources. |
| Warm load | Load where relevant stored resources may be reused. |
| Network request | Communication to retrieve or submit information. |
| Payload | Data transferred in a request or response. |
| Main thread | Browser's primary execution area for many display and interaction tasks. |
| Memory leak | Retaining memory that is no longer needed. |
| Layout shift | Visible content changing position unexpectedly. |
| Throttling | Deliberately limiting connection or processing capacity for testing. |

## Tools and environments
| Term | Meaning |
|---|---|
| DevTools | Browser tools for inspecting application behavior. |
| Incognito | Separate browsing session whose local session data is generally discarded on closure. |
| Cross-browser testing | Checking behavior across browsers. |
| Cross-device testing | Checking behavior across physical or emulated devices; distinguish the two. |
| Playwright | Browser testing tool that can launch interactive environments for manual checks. |
| Device emulation | Simulating selected device characteristics, not using the physical device. |
| Chromium | Browser technology used by Chrome and others. |
| WebKit | Browser engine technology used by Safari; Playwright WebKit is not actual iPhone Safari. |
| Staging | Separate environment used for testing before release. |
| Production | Live environment used by intended users. |

## Measurements
ms: milliseconds (1000 ms = 1 second). s: seconds. KB/MB: data size units. LCP (Largest Contentful Paint): when the largest qualifying visible content element is displayed. INP (Interaction to Next Paint): responsiveness to user interactions. CLS (Cumulative Layout Shift): score for unexpected visible content movement. TTFB (Time to First Byte): time until response begins arriving after request/navigation starts, specify measurement context. p75: 75th percentile, value at or below which approximately 75% of measurements fall; p95 analogous. Do not infer percentiles from a single sample.

## IDs
TC-001 test case; PERF-001 performance; FUNC-001 functional; VIS-001 visual; UX-001 usability; COMP-001 compatibility; AI-001 AI-output finding; EV-001 evidence. Use stable unique IDs across documents.

## Attribution terms (when applicable)
- Reviewer: the named report author responsible for human-performed manual testing, evidence collection and application evaluation. References to the reviewer refer to that individual; describe only responsibilities actually performed.
- AI-assisted analysis: AI support for investigation guidance, evidence interpretation, findings classification and documentation. Distinguish this from manual testing and firsthand observations performed by the reviewer.
