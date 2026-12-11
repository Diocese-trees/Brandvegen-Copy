# No-Code Mode (manual verification)

Use this when you cannot run code or cannot reach the linter script, for example in a chat app with no code tool. It gives you a careful manual check. It is not exact, and every result must say so.

## Why it exists

Language models miscount words and characters when they estimate. The linter script is exact, but some hosts cannot run it. This procedure cuts the error rate by making the count explicit and by leaving a safety margin.

## Rules

1. Never state a count as exact. Write "manual count: 77 words (run the script to confirm)".
2. Aim inside the limit with a margin. For Email 1 aim for 76-78 words so a small miscount still lands in 74-80.
3. If the count is within 3 of a limit, shorten or lengthen the draft to move away from it, then recount.

## Word count

1. Copy the text that counts. For Email 1 that is the greeting to the last body line. Leave out the subject, the P.S. and the signature.
2. Rewrite it as a numbered list, one word per number, 1, 2, 3 and so on. Treat "don't" and "follow-up" as one word each.
3. The last number is the count. Do this in blocks of ten so you can see each block is full.

## Character count (ads, subject lines, headlines)

1. Write the text one character group at a time, five characters per group, spaces counted as characters.
2. Add the groups. Google RSA headlines must be 30 characters or fewer and descriptions 90 or fewer.
3. If a line is within 2 characters of the limit, shorten it.

## Banned words and shapes

1. Read the draft once, slowly, against `lint_rules` (the banned words, banned phrases, weakener words and sentence shapes).
2. List every hit and replace it with a plainer word.
3. Check for dashes, exclamation marks, links, bold and bullets in cold email and LinkedIn posts.

## The 12-word summary test

Write the first 150 characters as a 12-word summary. If the pain, the proof and the free slice do not all survive, rewrite the opening.

## Report format

End the audit with a short block:

```text
Manual check (not exact)
Words: 77 (limit 74-80)   Subject: 31 chars (limit 50)
Banned terms found: none   Dashes/links/!: none
Confirm with: python3 brandevegen_lint.py email draft.txt
```
