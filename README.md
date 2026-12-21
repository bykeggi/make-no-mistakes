# Make No Mistakes (MNM)

A platform-agnostic framework of agent skills for precise, safe, and efficient AI-assisted software engineering.

> **Status: development preview — not yet released.**
> - **License: Apache-2.0** (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)).
> - **Third-party component provenance and redistribution clearance: pending.**
> - Packaged skills are **not runtime-validated**; package↔source parity is ongoing.
> Do not treat any implementation here as verified acceptance.

**Build precisely. Verify proportionately. Preserve what works. Learn continuously.**

## Core principle

Optimize in this order: **Simplest → Safest → Fastest**. Safety is a binding constraint, never traded away for speed. Among safe options, choose the smallest change and shortest path to a verified result.

## Governance

- The human owner retains final decision and acceptance authority.
- Execute only explicitly authorized tasks; default to fix-only implementation.
- Agent testing, commits, pushes, integrations and releases each require their own authorization.
- Never present implementation as verified acceptance; never claim a skill was loaded or enforced without evidence.

## Repository layout

```
AGENTS.md                 Governance and scope for agents working on MNM
core/POLICIES.md          Canonical policy foundation (MNM-01–31 + 28 refinements)
skills/mnm-*/             Packaged skills (SKILL.md + agents/ + assets/ + references/)
sources/                  Original .docx policy sources, staged source skills,
                          sources/third-party/ staging, INVENTORY.md, RECONCILIATION_REGISTER.md
```

## Skills (15 packaged)

| Skill | Purpose |
| --- | --- |
| `mnm-required-skills-preflight` | Discover and read applicable skills before work; domain routing map |
| `mnm-explicit-request-enforcement` | Do exactly what is asked; no scope creep or assumed authority |
| `mnm-plan-continuity-enforcement` | Honor accepted plans, checkpoints and decisions; no regression |
| `mnm-lean-execution` | Smallest safe next task; reuse evidence; proportionate verification |
| `mnm-development-execution-enforcement` | Development prompts, evidence-first diagnosis, fix-only, DEV1 handoff |
| `mnm-development-worktree-discipline` | Verified worktrees, protected work, release isolation |
| `mnm-break-me-not` | Mandatory post-implementation adversarial challenge (MNM-26/30) |
| `mnm-millisecond-performance-engineering` | Comparable, evidence-led performance measurement |
| `mnm-lookateme` | Evidence-led SEO/AEO/GEO discoverability and PR headline clarity |
| `mnm-positive-framing` | Constructive, factual engineering communication |
| `mnm-crystal-clear` * | Clear, evidence-led documentation for non-technical readers |
| `mnm-execution-compliance-evaluation` * | Evaluate outputs against applicable skills and acceptance criteria |
| `mnm-qa-compass` * | Human-led, AI-assisted QA investigation and reporting |
| `mnm-slop-not` * | Detect and prevent low-quality or misleading AI-assisted output |
| `mnm-proof-of-build` * | Human-led freelance prototyping and delivery guidance |

\* Newly folded from the Development-QA delta; package parity, ownership and runtime validation pending.

## Using MNM

MNM is designed for AI coding/agent assistants. Each skill's `SKILL.md` is its entrypoint; `references/` hold detail loaded on demand. Platform adapters and optional external companions are conditional under MNM-29 and are not prerequisites. Installation and runtime behavior are **not yet validated**.

## License

Licensed under the **Apache License, Version 2.0** — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). MNM-authored policies and skills are original MNM intellectual property. Third-party-derived material (under `sources/third-party/`) retains its own upstream licenses and attribution, recorded in [`NOTICE`](NOTICE) and governed by their respective terms. Applying Apache-2.0 to MNM-original content grants no redistribution rights over any third-party component whose license forbids it; those remain pending provenance clearance.

## Open items before release

1. ~~Owner license decision~~ — **decided: Apache-2.0**. Remaining: complete `NOTICE` attribution and resolve third-party redistribution rights (item 2).
2. Third-party provenance, pinned revisions, licenses and compatibility evidence (`sources/third-party/`).
3. Ownership confirmation for skills that also appear in external catalogs.
4. Package↔source parity and runtime validation.
5. Canonical-consolidation approval and final repository design.
