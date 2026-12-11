# Brandevegen for any chat app ({{VERSION}})

For Perplexity, Grok, Microsoft Copilot, Le Chat, DeepSeek and similar.

## Install

1. Start a new chat or Space. Paste `1-paste-first.txt` as your first message (or as the space or project instructions if the app has them).
2. Attach the files in `attach/` if the app allows uploads. If it does not, paste `COMMANDS.md` only when you need it.
3. Type `/start`.

## Exact counts

These apps often cannot run code, so replies use No-Code Mode and say "manual count". For exact numbers, run the linter on your own computer: `python3 brandevegen_lint.py email draft.txt` (the script is in `keep-on-your-computer/`; do not upload it to the chat).
