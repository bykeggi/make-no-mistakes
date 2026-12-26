# Make No Mistakes (MNM)

A platform-agnostic framework of agent skills for precise, safe, and efficient AI-assisted software engineering.

> **Release record:** v0.1.0. The owner-approved canonical foundation contains MNM-01–31 and 28 refinements. The [compatibility evidence](#compatibility-evidence) describes the scope of the reported checks. See [LICENSE](LICENSE) and [NOTICE](NOTICE) for Apache-2.0 terms and attribution.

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

\* Folded from the Development-QA delta and shipped in v0.1.0. The project reported Codex read-only checks. Full canonical mapping, source and installed-package parity, and broader runtime validation remain pending. See NOTICE for specific catalog-ownership exceptions.

## Using MNM

MNM is a collection of agent skill packages. Each package has a `SKILL.md` entrypoint. Supporting references are read when relevant, and `agents/openai.yaml` carries platform-specific metadata. Available packages can be installed by a supported mechanism and discovered by the runtime. Instruction loading and activation depend on the runtime and must be observed in the session. Read-only and write-enabled execution are separate scopes. Behavioral compliance requires evidence from actions and outcomes.

## Compatibility evidence

The results below are historical project reports. The checkout does not provide independently reproduced case-level evidence for them. The two ChatGPT counts cover different reported checks, with overlap unspecified.

| Runtime | Documented evidence and scope | Pending or limited coverage |
| --- | --- | --- |
| Codex CLI | Reported 15/15 PASS in read-only skill checks. A separate plugin smoke report recorded installation and enablement at 0.1.0. | Installed-file equivalence, write-enabled cases and reproducible behavioral evidence remain pending. |
| ChatGPT | Reported 4/15 PASS in individual skill checks (free, manual) and 8/8 in a separate consolidated integration check. | Full individual coverage, case overlap, activation evidence and write-enabled behavior remain unestablished. |
| Claude | Plugin smoke report recorded discovery of 15 skills through `claude plugin details`. | Actual instruction loading, invocation and behavior remain unverified. |
| OpenCode | Manual copy guidance is documented. | Installation, discovery, invocation and behavior are unverified in the release record. |
| API-based execution | No executed cases recorded in the release documentation. | Delivery, context and permission behavior remain pending. |
| Atlas | No executed cases recorded in the release documentation. | Loading, activation and behavior remain pending. |

See [CHANGELOG.md](CHANGELOG.md) for the historical release record.

## Install

**Reproducible v0.1.0 source.** The `v0.1.0` tag identifies commit `b0249393c7aadb2bc75734b8e4e1ab702b46a980`. For a repeatable manual install, select that exact revision in a clone and copy the intended complete skill folders into the runtime's supported skill directory. Record the commit and copied folders. This reproduces the tagged source selection. Later working-tree changes require a separately identified source revision or snapshot. An immutable marketplace install and a separate release archive are not established by the documented installation evidence.

**Codex CLI development install.** The directory URL below follows mutable `main`. Run it inside Codex:

```
$skill-installer install https://github.com/bykeggi/make-no-mistakes/tree/main/skills/mnm-development-execution-enforcement
```

The documented manual locations are `~/.agents/skills/` for user scope and `<repo>/.agents/skills/` for project scope. Restart Codex after copying. To request a skill explicitly, use its `$mnm-<name>` invocation or select it from `/skills`. Confirm the actual instructions were loaded for the task. A mention, directory listing or install status alone gives no activation evidence.

**OpenCode manual copy.** The documented destination is `~/.config/opencode/skills/` or the configured project skill directory. For another runtime, use manual copy only if that runtime exposes a supported skill directory.

**Plugin marketplaces.** The repository root contains the Claude and Codex plugin manifests and the marketplace entries. These documented repository-based mechanisms do not specify an exact revision. Claude Code:

```
/plugin marketplace add bykeggi/make-no-mistakes
/plugin install make-no-mistakes@make-no-mistakes
```

For Codex, the documented marketplace source is `[marketplaces.mnm] source = "https://github.com/bykeggi/make-no-mistakes.git"` in `~/.codex/config.toml`. Install `make-no-mistakes` from that marketplace. Treat repository-based installs without an exact source revision as development inputs.

## License

MNM-authored material is licensed under the **Apache License, Version 2.0**. The public package excludes the separately licensed upstream components identified in [NOTICE](NOTICE). Upstream license and attribution terms continue to apply, and the recorded catalog-ownership exceptions remain open. See [LICENSE](LICENSE).

## Remaining work (post-v0.1.0)

1. Confirm catalog ownership for the overlapping identities listed in NOTICE. The project records pins for ThreeUI and antialgorithm and an external-reference-only decision for Scrolltide.
2. Complete original-source and installed-package parity, write-enabled and multi-runtime validation, and reproducible release evidence. The historical changelog records broader validation as work toward v0.2.0.
