# Maintenance, Sync and Backup Policy

This policy keeps the three Brandevegen repos consistent and recoverable.

## The three repos

| Repo | Role | Changes how |
| :--- | :--- | :--- |
| `Brandvegen` | Original v1.3a release | Docs only (README, FAQ, DISCLAIMER). Engine files stay at v1.3a unless you decide to promote a release. |
| `Brandvegen-Copy` | Shadow edition, source of truth | All engine and doc changes start here. Holds `builds/` and `downloads/`. |
| `Brandvegen-Claudette` | Claude-native build | Generated from the shadow edition with `scripts/build_claude.py`. Do not edit by hand. |

## Update procedure

1. **Backup.** Before any change, push the current `main` of the repo to a branch named `backup/YYYY-MM-DD` (add a suffix if you make more than one a day).
2. **Change the shadow edition.** Edit files, then run `python scripts/test_brandevegen.py`. All tests must pass.
3. **Log it.** Add an entry to `CHANGELOG.md` and bump the version if rules changed.
4. **Rebuild the Claude build.** Run `python scripts/build_claude.py ../brandevegen-claudette` (adjust the path to your checkout). It rewrites the `brandevegen/` skill folder and `downloads/brandevegen-claude.skill`, leaves `evals/` alone and copies `README.md`, `FAQ.md` and `DISCLAIMER.md`.
5. **Rebuild the downloads.** Run `python3 scripts/build_downloads.py` to regenerate every file in `downloads/` (the zips, the Claude `.skill`, `SHA256SUMS.txt`, `README.md`) and `builds/original-repo-downloads.md`. Copy that last file to `Brandvegen/downloads/README.md` so the original repo's download links stay current. Never edit the zips by hand. Edit `builds/` or the source files and rebuild.
6. **Check the Claude build.** Run the linter state check from inside it:
   `python brandevegen/scripts/brandevegen_lint.py state brandevegen/assets/state.json`
7. **Commit and push** each repo. Use the same commit subject in all three so history lines up.
8. **Shared docs.** `FAQ.md` and `DISCLAIMER.md` are identical in all three repos. `README.md` differs only in the install, layout and intro blocks.

## Rules

- Never edit `Brandvegen-Claudette` directly. Change the shadow edition and rebuild.
- Never force-push `main`. Backup branches are never deleted.
- A rule change (word limits, gates, banned words) needs a test added or updated first.
- Docs in Markdown contain no em dashes or en dashes. The test suite enforces this.
