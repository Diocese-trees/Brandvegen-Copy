# Brandevegen Skill for Gemini web ({{VERSION}})

A real Gemini Skill with no code: `SKILL.md`, reference text files and one template. No scripts, no code files, no Python.

## Install

1. Download `brandevegen-gemini-web-skill-{{VERSION}}.zip`. Do not unzip it. `SKILL.md` is at the top of the zip, which is what Gemini needs.
2. Open gemini.google.com, click **Customize** in the sidebar (under **More** if you do not see it), then **Skills**.
3. Click **Create**, then **Upload**, choose the zip, and click **Upload**.
4. Review the name (`brandevegen`) and description, then click **Create**.
5. In a chat, ask for your goal in plain words or type `/start`. Gemini loads the skill when your request matches it.

## Good to know

- Skills are for people 18 or over who are signed in to Gemini. They work on the web app, the Mac app and the mobile app. Sharing works on the web app only.
- Google lists a 100 MB upload limit. This skill is under 100 KB.
- To update the skill, upload the whole zip again. Google does not let you edit reference files one by one.
- If the upload fails, check that the zip has no hidden files such as `.DS_Store`. This zip has none.
- Checks are manual (No-Code Mode): the assistant numbers words to count them, scans `lint_rules`, keeps a margin from each limit and labels counts "manual count". They are careful but not exact.

## Gem instead?

Use the `gemini-web` bundle (a Gem) if you prefer pasting instructions. The Antigravity bundle is separate and includes code.

Steps follow Google's Gemini Apps help page for skills at build time. The interface can change.
