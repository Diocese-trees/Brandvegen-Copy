VERIFICATION (ChatGPT)
Counting words and characters by eye is unreliable, so use code when you can.
- Turn Code Interpreter on. The linter brandevegen_lint.py is in Knowledge and is normally at /mnt/data/brandevegen_lint.py (search /mnt/data if not).
- To check a draft: save it to /mnt/data/draft.txt and run: python /mnt/data/brandevegen_lint.py email /mnt/data/draft.txt . Other modes: followup (add --final for the last one), ai-summary, linkedin, carousel, coherence, google-rsa, rubric, state. Report the exact counts and fixes.
- If the file is missing or code will not run, do not stop. Use No-Code Mode (NO_CODE_MODE.md in Knowledge), label every count "manual count", and tell the user once that the script gives exact counts.
