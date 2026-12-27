#!/usr/bin/env python3
"""
Build the Claude-native skill from this repo (the shadow edition).

Usage: python scripts/build_claude.py <path-to-claudette-checkout>

Rewrites <out>/brandevegen/{SKILL.md,scripts,references,assets} and <out>/downloads/. Leaves
<out>/brandevegen/evals untouched, and copies FAQ.md, DISCLAIMER.md, SECURITY.md and the
Claude README into <out>.
"""
import hashlib
import shutil
import sys
import zipfile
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
    if out == ROOT or ROOT in out.parents:
        sys.exit("Refusing to build inside the source repo. Pass the Brandvegen-Claudette checkout path.")
    skill = out / "brandevegen"
    for sub in ("scripts", "references", "assets"):
        shutil.rmtree(skill / sub, ignore_errors=True)
        (skill / sub).mkdir(parents=True, exist_ok=True)
    (skill / "evals").mkdir(exist_ok=True)

    shutil.copy(ROOT / "scripts" / "brandevegen_lint.py", skill / "scripts")
    for src in [*(f for f in ROOT.glob("docs/*.md") if f.name not in ("MAINTENANCE.md", "VERSIONS.md")), ROOT / "templates" / "working-templates.md",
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

    for name in ("FAQ.md", "DISCLAIMER.md", "SECURITY.md"):
        shutil.copy(ROOT / name, out / name)
    overlay = ROOT / "claude-overlay"
    shutil.copy(overlay / "README.md", out / "README.md")
    for q in (overlay / "evals").glob("*"):
        shutil.copy(q, skill / "evals" / q.name)
    for pyc in out.rglob("__pycache__"):
        shutil.rmtree(pyc, ignore_errors=True)
    # downloads/: the installable .skill (reproducible zip, SKILL.md inside the brandevegen/ folder)
    dl = out / "downloads"
    dl.mkdir(exist_ok=True)
    for old in dl.glob("*"):
        old.unlink()
    target = dl / "brandevegen-claude.skill"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in skill.rglob("*") if p.is_file()):
            zi = zipfile.ZipInfo(f"brandevegen/{f.relative_to(skill).as_posix()}", (2026, 12, 11, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            z.writestr(zi, f.read_bytes())
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    (dl / "SHA256SUMS.txt").write_text(f"{digest}  {target.name}\n", encoding="utf-8")
    (dl / "README.md").write_text(
        "# Downloads\n\n`brandevegen-claude.skill` is the installable Claude skill (a zip with the `brandevegen/` folder).\n\n"
        "- Claude app or claude.ai: Settings, Skills, upload the file.\n"
        "- Claude Code: unzip it into `~/.claude/skills/` or your project's `.claude/skills/`.\n\n"
        "Verify: `sha256sum -c SHA256SUMS.txt`. Generated from `Brandvegen-Copy` by `scripts/build_claude.py`; do not edit by hand.\n"
        "Bundles for other AI apps (Gemini, ChatGPT, Antigravity, Cursor, Windsurf, local models) are in "
        "`Brandvegen-Copy/downloads`.\n", encoding="utf-8")
    print(f"Built Claude skill in {skill} and {target.name}")


if __name__ == "__main__":
    main()
