# Changelog

## v1.3c (Dec 2026)

### Why
Repo health check: both repos were in sync and all tests passed, but the universal setup assumed every host could run `python scripts/...` and take a 9.5k character `SKILL.md`. Chat apps such as Gemini web cannot run repo scripts, and ChatGPT caps instructions at 8,000 characters.

### Added
- `downloads/`: one bundle per AI app (Gemini web, ChatGPT, Antigravity, Cursor, Windsurf, AGENTS.md agents, local models, generic chat) with install steps, checksums and a README.
- `scripts/build_downloads.py` and `builds/` (compact core instructions under 4.1k characters, per-host verification blocks, `count_snippet.py`).
- No-Code Mode (`docs/NO_CODE_MODE.md`) and a generated `lint_rules.md` so hosts without code still check copy against the banned lists.
- `SKILL.md` falls back to No-Code Mode when code cannot run, and lists `python3`, `python` and `py`.
- The Gemini web bundle is code-free: no scripts or code files, no mention of Python, 9 knowledge files, manual checks only. Enforced by the build and by tests.
- `gemini-web-skill` bundle: a code-free Gemini Skill (`SKILL.md` at the zip root, references, one template) for Customize, Skills, Upload. The Antigravity skill stays separate and keeps its linter.
- 16 new tests (41 total): bundle limits, one zip per host, Antigravity frontmatter, both Gemini bundles have no code.

### Fixed
- `FAQ.md` pointed at `docs/MAINTENANCE.md`, which only exists in this repo.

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
