# Brandevegen for Google Antigravity ({{VERSION}})

A standard skill folder (`SKILL.md` with references, scripts and resources).

## Install

1. Unzip. You get `.agents/skills/brandevegen/`.
2. For one project: copy `.agents` into the project root, so you have `<project>/.agents/skills/brandevegen/`.
3. For all projects: copy the `brandevegen` folder to `~/.gemini/config/skills/brandevegen/`.
4. Older Antigravity setups read `.agent/skills/` (no "s"). If the skill does not appear, rename the folder to match.
5. In Antigravity, type `/brandevegen`, or just describe your goal. The agent picks the skill from its description.

## Python

The linter needs Python 3.6 or newer and no packages. The agent runs `python3 scripts/brandevegen_lint.py` from the skill folder. If Python is missing it falls back to No-Code Mode (`references/NO_CODE_MODE.md`) and labels counts "manual count".

Paths reflect the Antigravity skills docs at build time. Check antigravity.google/docs/skills if the folder layout changes.
