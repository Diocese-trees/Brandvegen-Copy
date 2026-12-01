#!/usr/bin/env python3
"""
Build the Claude-native skill from this repo (the shadow edition).

Usage: python scripts/build_claude.py <path-to-claudette-checkout>

Rewrites <out>/brandevegen/{SKILL.md,scripts,references,assets}. Leaves
<out>/brandevegen/evals untouched, and copies FAQ.md, DISCLAIMER.md and the
Claude README into <out>.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REPLACEMENTS = [
    ("memory/state.json", "assets/state.json"),
    ("memory/MEMORY_TEMPLATE.md", "assets/MEMORY_TEMPLATE.md"),
    ("templates/working-templates.md", "references/working-templates.md"),
    ("docs/", "references/"),
    ("`COMMANDS.md`", "`references/COMMANDS.md`"),
]


def convert(text: str) -> str:
    for a, b in REPLACEMENTS:
        text = text.replace(a, b)
    return text.replace("references/references/", "references/")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    skill = out / "brandevegen"
    for sub in ("scripts", "references", "assets"):
        shutil.rmtree(skill / sub, ignore_errors=True)
        (skill / sub).mkdir(parents=True, exist_ok=True)
    (skill / "evals").mkdir(exist_ok=True)

    shutil.copy(ROOT / "scripts" / "brandevegen_lint.py", skill / "scripts")
    for src in [*(f for f in ROOT.glob("docs/*.md") if f.name != "MAINTENANCE.md"), ROOT / "templates" / "working-templates.md",
                ROOT / "COMMANDS.md", *ROOT.glob("references/*")]:
        shutil.copy(src, skill / "references" / src.name)
    for name in ("state.json", "MEMORY_TEMPLATE.md"):
        shutil.copy(ROOT / "memory" / name, skill / "assets" / name)

    for f in [*skill.glob("references/*.md"), *skill.glob("assets/*")]:
        f.write_text(convert(f.read_text(encoding="utf-8")), encoding="utf-8")

    sk = convert((ROOT / "SKILL.md").read_text(encoding="utf-8"))
    sk = sk.replace(" Works on any LLM.", "")
    sk = sk.replace("Paths below are relative to this skill's folder.",
                    "Paths are relative to this skill's folder; run scripts from there.")
    (skill / "SKILL.md").write_text(sk, encoding="utf-8")

    for name in ("FAQ.md", "DISCLAIMER.md"):
        shutil.copy(ROOT / name, out / name)
    overlay = ROOT / "claude-overlay"
    shutil.copy(overlay / "README.md", out / "README.md")
    for q in (overlay / "evals").glob("*"):
        shutil.copy(q, skill / "evals" / q.name)
    for pyc in out.rglob("__pycache__"):
        shutil.rmtree(pyc, ignore_errors=True)
    print(f"Built Claude skill in {skill}")


if __name__ == "__main__":
    main()
