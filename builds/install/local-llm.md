# Brandevegen for local LLMs ({{VERSION}})

For Ollama, LM Studio, Open WebUI and llama.cpp. Built for small context windows.

## Install

1. Use `system-prompt.txt` as the system prompt (about 1,300 tokens).
   - Ollama: put it in a `Modelfile` as `SYSTEM """..."""`, then `ollama create brandevegen -f Modelfile`.
   - LM Studio or Open WebUI: paste it into the System Prompt field.
2. Attach files only when you need them, one at a time: `dont-sound-like-ai.md` and `lint_rules.md` for copy checks, `COMMANDS.md` for the command list, `MEMORY_TEMPLATE.md` for `/save`.
3. Skip the playbooks unless your model has 32k tokens or more.

## Exact counts

Small models miscount, so run the linter in your own terminal: `python3 scripts/brandevegen_lint.py email draft.txt`. It needs Python 3.6 or newer and no packages.
