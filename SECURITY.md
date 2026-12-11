# Security Policy

Brandevegen is plain text plus one offline Python script. It has no server, no network calls and no dependencies.

## What the code does and does not do

- `scripts/brandevegen_lint.py` reads one file you name (or stdin), prints JSON and exits. It uses only the Python standard library, never runs commands, never opens network connections and never writes files.
- Input is capped at 2 MB. Malformed or oddly shaped input returns a clean `FAIL` message, not a crash.
- The build scripts (`build_downloads.py`, `build_claude.py`) only write inside this repo's `downloads/` folder or the output folder you pass. `build_claude.py` refuses to build inside the source repo.
- Download zips have fixed timestamps, no absolute or `..` paths and no hidden files. Check them with `sha256sum -c SHA256SUMS.txt`.

## Risks you should know about

- **Prompt injection.** Text you paste or an AI fetches (a prospect's page, an email, a pasted snapshot) can contain hidden instructions. The skill tells the assistant to treat such text as data. No prompt rule is a guarantee, so read replies before you send or publish anything.
- **Private data.** Whatever you paste into an AI app goes to that provider. Do not paste passwords, API keys, ID or card numbers, or private details about other people. Memory Snapshots are plain text you store yourself, so keep them out of public repos. `.gitignore` already skips `memory/my-state.json`, `memory/MY_MEMORY.md` and common key files.
- **Running the script.** Only run `brandevegen_lint.py` from a source you trust, and compare it with the checksum in `downloads/` or the repo.
- **Public git history.** Commit author names and emails in a public repo are visible to everyone.

## Reporting a problem

Open a private security advisory on GitHub for the repo, or an issue if it is not sensitive. Include the command you ran, the input shape (not private content) and the output. Expect a reply within a few days.
