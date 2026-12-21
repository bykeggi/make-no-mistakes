# Manual investigation playbook

Select by symptom and risk, not a mandatory exhaustive checklist. Record exact actions, expected and actual behavior, environment, evidence and result. Ask the user to perform checks; AI does not operate the tests.

## Coverage
| Area | Checks |
|---|---|
| Functional | Happy path, invalid/empty/boundary inputs, repeated actions, interruption/recovery, refresh/back, session expiry, error states, authorized role boundaries |
| Performance | Initial load, login, dashboard, navigation, search/filter, pagination, data retrieval, forms, report/export, repeated use, caching, mobile responsiveness |
| Visual | Layout, typography, alignment, clipping, responsive breakpoints, themes, loading/error states, visual consistency against approved design |
| Usability | Task completion, clarity, feedback, accessibility basics, keyboard/focus, touch, scrolling, recovery and perceived responsiveness |
| Compatibility | Browser engines, viewport/device profiles, session and network conditions |
| AI output | Compare to supplied requirements/reference, inspect factual/visual/audio quality as relevant, distinguish subjective judgment from measurable defects, manually validate AI suggestions |

## Environment isolation
Compare normal and incognito sessions, extension-disabled sessions where needed, cold and warm visits, relevant browsers, network/CPU constraints and extended use. Compare ordinary browsing on other websites only to help isolate device/browser/network issues; do not treat unrelated websites as equivalent workloads. Record differences rather than assuming incognito is a guaranteed cold cache. Use authorized synthetic data and stop on unexpected sensitive data or cross-environment effects.

## Manual Playwright environments
Use Playwright only to launch interactive browsers/device profiles for the user to operate manually, not scripted interaction or automated assertions. Desktop Chromium, Firefox and WebKit; Android profile with Chromium; iPhone profile with WebKit. Record actual browser build, profile, viewport and OS. Emulation is not physical-device testing, and Playwright WebKit is not installed iPhone Safari. Physical-device results are separate. Do not install tooling without authorization.

## DevTools symptom routing
- Network: request waterfall, timing, duplicate requests, failed requests, transfer size, cache behavior; inspect timing breakdown before blaming backend.
- Performance: main-thread long tasks, rendering, layout shifts, interaction delays; correlate with user-visible start/end.
- Console: errors and warnings; a warning alone is not a confirmed defect.
- Application: storage, session, cache and service workers; avoid destructive clearing unless authorized and necessary.
- Memory: repeated workflow and retained objects where degradation is observed; growth alone does not prove a leak.
- Elements: DOM, computed styles, layout and interaction blockers.
- Lighthouse: optional lab diagnostics; do not represent lab results as field Core Web Vitals.

## Performance measurement
Define action start, meaningful feedback, usable content and confirmed completion separately. Record cold/warm state, data size, browser/device/network, environment, revision, sample count and individual timings or summary with method. Separate development compilation from production-mode runtime; do not add overlapping timing spans. Use comparable conditions and report variation; do not infer percentiles from one run. Provisional ordinary-workload targets from mnm-millisecond-performance-engineering: feedback 50 ms, warm navigation 100 ms, routine database execution 50 ms (excluding network), routine server action 300 ms, cold dashboard 800 ms, login to usable dashboard 1000 ms. These are aspirational, not universal requirements; adjust to agreed constraints. Good field Core Web Vitals reference: LCP <=2.5 s, INP <=200 ms, CLS <=0.1 at p75. Do not equate these with end-to-end workflow completion. Severity depends on business impact, not duration alone.

## Completion gate
Check relevant reproduction, expected/actual behavior, evidence, environmental controls, cross-browser/device coverage, timing conditions and redaction. Mark gaps explicitly. Use smallest additional check that can resolve uncertainty; stop when sufficient evidence exists or a blocker prevents progress.

## Holistic exploratory assessment and continuous evidence
- Accept screen recordings as primary evidence when sufficient. Inspect relevant sequences, transitions, hovering, cursor positioning, repeated interactions and state changes. Treat cursor cues as investigation leads, not proof. Record timestamps or intervals and extract frames only when useful. Disclose sampled-frame versus continuous-motion review and unavailable evidence.
- Establish prototype/MVP/staging/production context, intended users, supported devices, target countries and purpose. Distinguish physical devices, emulation and desktop. Report unsupported-device observations separately, not as confirmed supported-platform defects. Check localization of language, currency, formatting, limits and instructions.
- Inspect complete workflows for hierarchy, terminology, iconography, imagery, navigation, motion, complexity, accessibility and consistency. Coordinate mnm-slop-not for cumulative quality; do not infer AI authorship.
- Compare initial, idle, loading, empty, error, retry, success and completion feedback with triggering actions and actual conditions. Record expected and actual behavior and evidence; distinguish visual symptoms from verified functional failures. A retry label alone does not establish whether an attempt occurred.
- Assess whether unfamiliar users understand names, metrics, scores, icons and actions. Check contextual hints and explanations. Record firsthand reactions as qualitative evidence; do not generalize to all users or equate perceived credibility with actual security.
- Treat console errors, failed requests, public implementation details and browser warnings as diagnostics. Link to affected workflows before assigning functional impact or severity. Separate observed diagnostics, confirmed defects, suspected causes and unverified consequences. Do not infer backend failure or compromise from isolated messages.
