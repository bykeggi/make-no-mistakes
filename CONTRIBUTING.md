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
CI runs `.github/workflows/validate.yml` on every push/PR — it checks skill structure, frontmatter, icons, reference-link integrity, and that all `mnm-<id>` cross-references resolve. Make it pass locally too:
```bash
python3 .github/scripts/validate.py   # if present, or replicate the CI steps
```

## Licensing
By contributing you agree your contributions are licensed under the project's **Apache-2.0** license. Keep attribution notices intact.

## Review
The maintainer (@bykeggi) holds final acceptance. A passing CI check is required but not sufficient — human review is the gate.
