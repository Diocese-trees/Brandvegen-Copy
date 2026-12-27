# Versions

Only the latest version, **v1.3c**, lives on `main` in every repo. Older versions are kept as read-only archive branches so nothing is lost. Do not build on them.

| Version | Status | Where to find it |
| :--- | :--- | :--- |
| v1.3c (Dec 2026) | **Current** | `main` in `Brandvegen`, `Brandvegen-Copy` and `Brandvegen-Claudette` |
| v1.3b (Dec 2026) | Archived | Branch `archive/v1.3b` in `Brandvegen` |
| v1.3a (original release) | Archived | Branch `archive/v1.3a` in `Brandvegen` |

To look at an old version: `git clone -b archive/v1.3a https://github.com/Diocese-trees/Brandvegen.git`

## v1.3c (current)

- One download per AI host in `downloads/`: Claude, Gemini web (Skill and Gem, no code), ChatGPT, Google Antigravity, Cursor, Windsurf, AGENTS.md agents, local models and any chat app. Each is a generated, checksummed file.
- No-Code Mode for apps that cannot run Python (`docs/NO_CODE_MODE.md`).
- Compact core instructions that fit ChatGPT's 8,000-character limit.
- Hardened linter: handles byte-order marks, curly quotes, non-UTF-8 files and malformed JSON without crashing, and caps input at 2 MB.
- 59 tests, `SECURITY.md`, `DISCLAIMER.md` and `FAQ.md`.

## v1.3b (archived)

- `SKILL.md` cut from 122 to 88 lines, with a trigger description that matches plain requests.
- `followup` lint command and extra email warnings.
- Step-by-step README with sample prompts, FAQ, disclaimer, credits and the Advegen brand kit.
- Claude build script and 25 tests.
- Limits: no per-host downloads, so chat apps that could not run scripts had no clean path.

## v1.3a (archived, original release)

- A single universal `SKILL.md` (about 9.5k characters) with five modules, slash commands, quick-pick actions and a portable memory snapshot.
- Offline linter and 19 tests.
- Limits: assumed every host could run Python and take the full instructions; the linter crashed on some malformed input and missed banned phrases written with curly quotes.

## How a release replaces the old one

1. Push a `backup/YYYY-MM-DD` branch in all three repos.
2. If the outgoing version has no archive branch yet, push `archive/<version>` from its last commit.
3. Ship the new version to `main` in all three repos (`docs/MAINTENANCE.md`).
4. Add the outgoing version to this file and to `CHANGELOG.md`.
