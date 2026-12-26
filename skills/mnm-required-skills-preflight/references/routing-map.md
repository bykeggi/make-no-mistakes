# Skill routing map

Use the current installed registry as the authority for exact identifiers and availability. Use this map as the authoritative MNM skill-selection reference. Read each selected skill's actual entrypoint. Resolve native and legacy identities using the preflight entrypoint. For mixed-domain requests, combine applicable entries into one selection using the preflight entrypoint. Route screenshots, reports and corrections against that selection unless they materially change the task or applicable requirements.

Classify by the requested outcome and authorized operations. For a simple request, apply only matching requirements. Where a full MNM checkout is available, resolve document shorthand through the [skill abbreviation registry](../../../core/skill-aliases.json).

Shipped MNM skills use their exact `mnm-*` identifiers. Separately installed legacy counterparts have distinct identities. Optional external extensions follow the [external skill rules](external-skills.md). Unshipped candidates are proposals or privately staged capabilities outside the public package. Candidate status grants no activation or redistribution authority.

| Domain / trigger | Apply (native MNM first) |
| --- | --- |
| Development decisions involving coding-agent prompts, architecture, implementation, debugging, Git or release. Route agent reports here when interpreting them for an engineering decision or preparing a development handoff | mnm-development-execution-enforcement (fresh read before every dev prompt), mnm-development-worktree-discipline, mnm-lean-execution, mnm-explicit-request-enforcement, mnm-plan-continuity-enforcement; Karpathy Guidelines **(optional)**. Mandatory for development, including single-worktree projects. |
| QA, bug reports, defect screenshots, manual acceptance, compatibility, AI-output QA | mnm-break-me-not for security/adversarial; mnm-qa-compass for human-led QA; mnm-development-execution-enforcement when proposing code changes. |
| Security, negative testing, adversarial hardening, proprietary exposure | mnm-break-me-not; development baseline for implementation; MNM-25. |
| Application latency, responsiveness, loading or performance regressions | mnm-millisecond-performance-engineering; mnm-qa-compass for diagnosis; development baseline for fixes. |
| UI/UX design, dashboard, website or prototype | design-taste-frontend, ui-ux-pro-max, impeccable-ui, hallmark **(all optional MNM-29)**; mnm-slop-not on actual rendered evidence. |
| Open creative choices, names, branding, visual concepts | antialgorithm **(optional external, not bundled)**; relevant design skills. |
| Immersive graphics, scroll-driven sites | threeui-visual-engineering **(optional external, not bundled)**, scrolltide-ai-studio **(external suggestion, not bundled; when authorized)**; applicable GSAP skills **(optional)**. |
| Animation | GSAP Core and GSAP framework plugins **(optional)** per framework and task; respect explicitly selected alternatives. |
| Documentation, QA reports, SOPs, handovers, business docs | mnm-crystal-clear; mnm-positive-framing for applicable engineering and stakeholder communications; relevant subject-domain skills. |
| Output, plan, prompt or execution-report compliance review | mnm-execution-compliance-evaluation when reviewing against acceptance criteria. Reuse the applicable draft or document review for shared criteria and preserve independent checks where required. |
| Marketing, PR, press releases, public blogs, SEO/AEO/GEO | mnm-lookateme; PR Headline Clarity within mnm-lookateme; mnm-positive-framing; mnm-crystal-clear for clarity. Preserve channel-specific rules. |
| Career correspondence, proposals, cover letters | mnm-positive-framing strategic communication; freelance/Upwork proposal depth deferred per AGENTS.md scope. |
| Prospective-client prototypes, development opportunities or authorized demonstration workflows | mnm-proof-of-build when the user requests prototype or demo guidance. A job advertisement alone grants no implementation, publication or deployment authority. |
| Subagent delegation and orchestration | mnm-development-execution-enforcement + MNM-28; Superpowers **(optional)** for planning, debugging, worktree isolation, review and verification. |
| Documents, PDFs, spreadsheets, presentations | Platform DOCX, PDF, spreadsheet or slides skills per requested format. |
| Skill creation, updates or questions about skills | Skill Creator. |

Include applicable installed plugin skills using current metadata and exact trigger conditions. Do not infer permission to run tests, create worktrees, send messages, install dependencies or take external actions from a skill's availability. Discover newly installed or renamed skills from the current registry when relevant. Do not treat this map as an exhaustive or frozen inventory.

*Provenance:* folded additively from the Development-QA delta (required-skills-preflight comparison). Staged candidates and external companions remain conditional under MNM-29 pending provenance, pin, license and compatibility review.
