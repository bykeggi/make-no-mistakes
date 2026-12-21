# Skill routing map

Use the current installed registry as the authority for exact identifiers and availability. This map is a routing aid, not a substitute for reading the actual entrypoints. Resolve renamed skills by current metadata; do not assume aliases exist. Select all matching rows for mixed-domain requests and reevaluate on every follow-up, including screenshots, agent reports and corrections.

Entries marked **(optional)** are MNM-29 external companions or staged candidates. Load them only when reviewed, pinned, authorized and available; otherwise continue with native MNM guidance. Staged candidates live under `sources/skills/` and `sources/third-party/` and are **not** installed, validated or cleared for redistribution.

| Domain / trigger | Apply (native MNM first) |
| --- | --- |
| Software development, coding-agent prompts, architecture, implementation, debugging, Git, release, agent reports | mnm-development-execution-enforcement (fresh read before every dev prompt), mnm-development-worktree-discipline, mnm-lean-execution, mnm-explicit-request-enforcement, mnm-plan-continuity-enforcement; Karpathy Guidelines **(optional)**. Mandatory for development, including single-worktree projects. |
| QA, bug reports, defect screenshots, manual acceptance, compatibility, AI-output QA | mnm-break-me-not for security/adversarial; qa-compass **(staged candidate, when available)** for human-led QA; mnm-development-execution-enforcement when proposing code changes. |
| Security, negative testing, adversarial hardening, proprietary exposure | mnm-break-me-not; development baseline for implementation; MNM-25. |
| Application latency, responsiveness, loading or performance regressions | mnm-millisecond-performance-engineering; qa-compass **(staged)** for diagnosis; development baseline for fixes. |
| UI/UX design, dashboard, website or prototype | design-taste-frontend, ui-ux-pro-max, impeccable-ui, hallmark **(all optional MNM-29)**; slop-not **(staged)** on actual rendered evidence. |
| Open creative choices, names, branding, visual concepts | antialgorithm **(staged/third-party, when authorized)**; relevant design skills. |
| Immersive graphics, scroll-driven sites | threeui-visual-engineering **(staged/third-party, when authorized)**, scrolltide-ai-studio **(external suggestion, not bundled; when authorized)**; applicable GSAP skills **(optional)**. |
| Animation | GSAP Core and GSAP framework plugins **(optional)** per framework and task; respect explicitly selected alternatives. |
| Documentation, QA reports, SOPs, handovers, business docs | crystal-clear **(staged, when available)**; relevant subject-domain skills. |
| Output, plan, prompt or execution-report compliance review | execution-compliance-evaluation **(staged, when available)**. |
| Marketing, PR, press releases, public blogs, SEO/AEO/GEO | mnm-lookateme; PR Headline Clarity within mnm-lookateme; mnm-positive-framing; crystal-clear **(staged)** for clarity. Preserve channel-specific rules. |
| Career correspondence, proposals, cover letters | mnm-positive-framing strategic communication; freelance/Upwork proposal depth deferred per AGENTS.md scope. |
| Subagent delegation and orchestration | mnm-development-execution-enforcement + MNM-28; Superpowers **(optional)** for planning, debugging, worktree isolation, review and verification. |
| Documents, PDFs, spreadsheets, presentations | Platform DOCX, PDF, spreadsheet or slides skills per requested format. |
| Skill creation, updates or questions about skills | Skill Creator. |

Include applicable installed plugin skills using current metadata and exact trigger conditions. Do not infer permission to run tests, create worktrees, send messages, install dependencies or take external actions from a skill's availability. Discover newly installed or renamed skills from the current registry when relevant. Do not treat this map as an exhaustive or frozen inventory.

*Provenance:* folded additively from the Development-QA delta (required-skills-preflight comparison). Staged candidates and external companions remain conditional under MNM-29 pending provenance, pin, license and compatibility review.
