# Brandevegen for Gemini web ({{VERSION}})

Runs as a Gem. No Python needed.

## Steps

1. Open gemini.google.com and choose **Gems**, then **New Gem**.
2. Name it `Brandevegen`.
3. Open `1-paste-into-gem-instructions.txt`, copy everything, and paste it into the Gem's **Instructions** box.
4. Under **Knowledge**, upload all 10 files from the `knowledge/` folder. Google's help pages cap a Gem at 10 knowledge files, and this bundle uses exactly 10.
5. Save the Gem and start a chat. Type `/start`.

## About exact counts

Gems cannot reliably run uploaded scripts. The Gem uses `NO_CODE_MODE.md` for careful manual checks and labels them "manual count". For exact counts, either ask it to use its code tool with `count_snippet.py`, or run the full linter on your own computer: `python3 brandevegen_lint.py email draft.txt` (get the file from the `chatgpt` bundle's `knowledge/` folder or the repo's `scripts/`).

## If the instructions box rejects the text

Google does not publish the Gem instruction limit. The instructions here are under 7,000 characters. If your Gem still refuses, paste the first 10 rules only and keep the rest in `knowledge/`.

## If your Gemini app offers a Skills upload

Use the `antigravity` bundle instead. It is a standard skill folder (`SKILL.md` plus references).
