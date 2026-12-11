# Brandevegen for Gemini web ({{VERSION}})

Runs as a Gem. This build contains no code: no scripts, no code files and no instructions to run anything.

## Steps

1. Open gemini.google.com and choose **Gems**, then **New Gem**.
2. Name it `Brandevegen`.
3. Open `1-paste-into-gem-instructions.txt`, copy everything, and paste it into the Gem's **Instructions** box.
4. Under **Knowledge**, upload all 9 files from the `knowledge/` folder. Google's help pages cap a Gem at 10 knowledge files, so there is one slot to spare.
5. Save the Gem and start a chat. Type `/start`.

## How checks work

The Gem uses No-Code Mode (`NO_CODE_MODE.md`): it numbers words to count them, scans the banned lists in `lint_rules.md`, keeps a safety margin from each limit and labels every count "manual count". Counts are careful but not exact, so leave a margin on tight limits.

## If the instructions box rejects the text

Google does not publish the Gem instruction limit. The instructions here are under 7,000 characters. If your Gem still refuses, paste the first 10 rules only and keep the rest in `knowledge/`.

## If your Gemini app offers a Skills upload

Use the `antigravity` bundle instead, and remove its code folder if you need a skill with no code. It is a standard skill folder (`SKILL.md` plus references).
