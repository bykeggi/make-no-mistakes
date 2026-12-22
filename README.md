# Make No Mistakes (MNM)

A platform-agnostic framework of agent skills for precise, safe, and efficient AI-assisted software engineering.

> **Status: v0.1.0 released** · `core/POLICIES.md` **owner-approved as canonical** (MNM-01–31, 28 refinements).
> - **License: Apache-2.0** (see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE)).
> - **Runtime validation:** 15/15 skills PASS on Codex CLI (read-only); 4/15 single-skill on ChatGPT (free, manual) + an 8/8 consolidated 8-skill integration test. Write-path + API/Atlas validation ongoing → v0.2.0.
> - **Third-party:** referenced, not bundled; threeui/antialgorithm pinned; `NOTICE` finalized (third-party clearance resolved 2026-12-22).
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
.github/                  CI workflow + issue/PR templates
README.md · LICENSE · NOTICE · CONTRIBUTING.md · CHANGELOG.md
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

\* Newly folded from the Development-QA delta; runtime-validated on Codex (read-only); package parity and ownership confirmation pending.

## Using MNM

MNM is designed for AI coding/agent assistants. Each skill's `SKILL.md` is its entrypoint; `references/` hold detail loaded on demand. Platform adapters and optional external companions are conditional under MNM-29 and are not prerequisites. Runtime validation is underway: 15/15 on Codex (read-only), 4/15 single-skill on ChatGPT, plus an 8/8 consolidated integration test; write-path and additional-runtime coverage is ongoing.

## Install

MNM skills follow the open [Agent Skills](https://agentskills.io) standard (`SKILL.md` + `references/` + `agents/openai.yaml`), so they work unchanged across runtimes. Pick yours:

**Codex CLI** — install one skill by its GitHub directory URL (run inside Codex):
```
$skill-installer install https://github.com/bykeggi/make-no-mistakes/tree/main/skills/mnm-development-execution-enforcement
```
Or place skill folders where Codex scans for skills — user scope `~/.agents/skills/`, project scope `<repo>/.agents/skills/` — then restart Codex. Invoke explicitly with `$mnm-<name>` (or `/skills`); implicit selection matches on the skill `name`, so mention the skill for guaranteed loading.

**opencode** — copy the skill folders into `~/.config/opencode/skills/` (or your project's skills dir).

**Any agent / manual** — clone and copy the skills you want:
```
git clone https://github.com/bykeggi/make-no-mistakes.git
cp -r make-no-mistakes/skills/mnm-* <your-agent-skills-dir>/
```

**One-command plugin install** — plugin and marketplace manifests are now included (`.claude-plugin/`, `.codex-plugin/`, `.agents/plugins/`); the repo root is the plugin, so the canonical `skills/` install in place. Claude Code:
```
/plugin marketplace add bykeggi/make-no-mistakes
/plugin install make-no-mistakes@make-no-mistakes
```
Codex: add the repo as a skills marketplace in `~/.codex/config.toml` (`[marketplaces.mnm] source = "https://github.com/bykeggi/make-no-mistakes.git"`), then install `make-no-mistakes`. The Claude manifest passes `claude plugin validate --strict`; the Codex path is schema-conformant but not yet smoke-tested (see Remaining work).

## License

Licensed under the **Apache License, Version 2.0** — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). MNM-authored policies and skills are original MNM intellectual property. Third-party-derived material is **referenced, not bundled** (see [`NOTICE`](NOTICE)); it retains its own upstream licenses and attribution, governed by their respective terms. Applying Apache-2.0 to MNM-original content grants no redistribution rights over any third-party component whose license forbids it.

## Remaining work (post-v0.1.0)

1. Confirm catalog ownership for skills that also appear in external catalogs (antialgorithm, crystal-clear, execution-compliance-evaluation). NOTICE third-party clearance was finalized 2026-12-22.
2. Full package↔source parity and multi-runtime + write-path validation → v0.2.0.
3. Smoke-test one-command plugin install end-to-end (Claude `marketplace add`/`install`; Codex marketplace). Manifests are added and the Claude one passes `claude plugin validate --strict`; live install + Codex verification remain → v0.2.0.
