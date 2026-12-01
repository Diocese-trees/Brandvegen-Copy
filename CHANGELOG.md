# Changelog

## v1.3b (shadow edition, Dec 2026)

Based on the untouched v1.3a main repo, kept as `brandevegen-backup-v1.3a`.

### Changed
- `SKILL.md` cut from 122 to 88 lines. The command list now lives only in `COMMANDS.md`.
- Trigger description rewritten so plain requests ("fix my LinkedIn", "I got a yes reply") activate the skill.
- Key rules now state why they exist, which helps smaller models follow them.
- `README.md`: removed one banned word so the repo passes its own linter.

### Added
- `followup` lint command: under 74 words, same thread, no links, optional `--final` referral close check.
- Email warnings for a missing `Reply with "yes"` ask, `[domain.com]` signature and `nope` opt-out.
- State validator now reports non-numeric values instead of crashing, and warns when emails are sent without warmup.
- 6 new regression tests (25 total).
- `docs/ARCHITECTURE.md` and this changelog.

### Docs and maintenance (Dec 2026)
- `README.md` rewritten with a step-by-step guide and sample prompts.
- Added `FAQ.md`, `DISCLAIMER.md`, `docs/MAINTENANCE.md` and `scripts/build_claude.py`.
- Added `claude-overlay/` (Claude README and trigger evals used by the build script).

### Credits (Dec 2026)
- README credits now name the document authors and the builder.

### Brand kit (Dec 2026)
- Added `references/Advegen-Brand-Kit.pdf` and a text summary in `docs/BRAND_KIT.md` (colors, type, logo rules).
- `SKILL.md` points to it for the Advegen Reference Preset.

### Unchanged
All gate rules, module rules, word limits, templates and playbook PDFs.
