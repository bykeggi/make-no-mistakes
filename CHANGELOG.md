# Changelog

All notable changes to **Make No Mistakes (MNM)** are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Versioning: [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-21
Initial release (v0.1.0).

### Added
- **15 agent skills** under `skills/mnm-*`: required-skills-preflight, explicit-request-enforcement, plan-continuity-enforcement, lean-execution, development-execution-enforcement, development-worktree-discipline, break-me-not, millisecond-performance-engineering, lookateme, positive-framing, crystal-clear, execution-compliance-evaluation, qa-compass, slop-not, proof-of-build.
- **`core/POLICIES.md`** — canonical policies MNM-01–31 with 28 refinements (owner-approved as canonical).
- Governance and docs: `AGENTS.md`, `README.md`, `NOTICE` (third-party attribution), `LICENSE` (Apache-2.0), `CONTRIBUTING.md`, issue templates (bug, proposal), PR template.
- **CI**: `.github/workflows/validate.yml` — validates skill structure, frontmatter, icons, reference links, and cross-reference resolution on every push/PR.

### Notes
- **Status (2026-12-21):** `core/POLICIES.md` is **owner-approved as canonical** (MNM-01–31, 28 refinements). Runtime validation: **15/15 skills PASS on Codex CLI** (read-only); **4/15 single-skill PASS on ChatGPT** (free, manual) plus an **8/8 consolidated 8-skill integration test**. Installed-package parity and write-path / API / Atlas validation remain in progress → v0.2.0.
- **Third-party companions are referenced, not bundled** (threeui, antialgorithm, scrolltide) — see `NOTICE`.
- Repository design: name `make-no-mistakes`, flat `skills/mnm-*` + `core/`; domain-folder grouping and a separate `adapters/` tree are deferred to v1.0.
