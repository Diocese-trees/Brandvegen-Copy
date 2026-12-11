# Brandevegen for ChatGPT ({{VERSION}})

Works as a Custom GPT or as a Project.

## Custom GPT

1. Open chatgpt.com, then **Explore GPTs**, then **Create**, then the **Configure** tab.
2. Name it `Brandevegen`. Paste `1-paste-into-instructions.txt` into **Instructions** (limit 8,000 characters; this file is under it).
3. Under **Knowledge**, upload every file in `knowledge/` (the limit is 20 files; this bundle has 10).
4. Under **Capabilities**, turn on **Code Interpreter**. This lets the GPT run `brandevegen_lint.py` for exact counts.
5. Save and type `/start`.

## Project

1. Create a Project. Paste the same instructions into the Project instructions.
2. Add the files from `knowledge/` as Project files.

## Checking that exact counts work

Paste a short draft email and type `/lint`. If the reply shows exact counts from the script, you are set. If it says "manual count", the script file was not found: re-upload `brandevegen_lint.py` and make sure Code Interpreter is on. The GPT still works in No-Code Mode either way.

Limits quoted here come from OpenAI's help pages and community reports and can change.
