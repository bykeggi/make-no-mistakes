# Contributing to Make No Mistakes (MNM)

Thanks for your interest. MNM is a platform-agnostic framework of agent skills for precise, safe, efficient AI-assisted software engineering. These guidelines keep it that way.

## Before you start
- Read the relevant skill's `SKILL.md` (and any `references/`) you plan to change.
- MNM is governed by its own principles: changes must be **additive** and must never silently weaken or replace existing policies, authorization gates, or safety constraints.
- For any **policy** change or **new skill**, open an issue first to agree scope before writing a PR.

## Skill structure (required)
Every skill lives at `skills/mnm-<id>/` with:
- `SKILL.md` — frontmatter `name: mnm-<id>` (must equal the folder), a one-line `description`, and an `# MNM <Title>` body.
- `agents/openai.yaml` — `display_name: "MNM …"`, icons `./assets/icon.svg`.
- `assets/icon.svg`
- `references/*.md` — detail loaded on demand (keep the entrypoint concise).
- Cross-references to sibling skills use the `mnm-<id>` identifier.

## Ground rules for changes
- **Platform-agnostic** — do not embed any single project's names, directories, branches, or product-specific rules.
- **No invented policy** — don't fabricate missing policy content; cite sources where a rule originates.
- **Preserve attribution** — retain upstream author names/licenses for any third-party-derived material (see `NOTICE`).
- **Fix-only by default** — small, scoped changes; no unrelated refactors.
- **Honest status** — mark draft vs validated accurately; don't present implementation as verified.

## Validation

GitHub Actions runs [the structural workflow](.github/workflows/validate.yml) on pushes to `main`, pull requests, and manual dispatch. Local execution uses the same validator as CI. From the repository root, use Python 3.12 to match the workflow and install the declared dependencies in your Python environment:

```text
python -m pip install -r .github/scripts/requirements.txt
python .github/scripts/validate.py
```

The validator in [validate.py](.github/scripts/validate.py) checks the shipped inventory, structured skill and plugin metadata, local references, and SVG icon assets. Check the reported paths if it exits nonzero. A successful structural check leaves canonical policy parity, runtime activation, behavioral compliance, installed-package equivalence and release artifact equivalence open for separate validation.

## Licensing
By contributing you agree your contributions are licensed under the project's **Apache-2.0** license. Keep attribution notices intact.

## Review
The maintainer (@bykeggi) holds final acceptance. A passing CI check is required but not sufficient — human review is the gate.
