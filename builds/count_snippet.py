# Brandevegen quick counter. Paste into any Python tool (Gemini code tool, a notebook, python.org shell).
# 1. Put the text between the triple quotes. For an email, paste ONLY what counts:
#    greeting to last body line (leave out Subject, P.S. and signature).
# 2. Run. Compare the numbers with the limits: Email 1 is 74-80 words (ceiling 90).
import re

text = """PASTE DRAFT HERE"""

words = re.findall(r"[\w'-]+", text)
print("words:", len(words))
print("characters (with spaces):", len(text))
for i, line in enumerate((l for l in text.splitlines() if l.strip()), 1):
    print(f"line {i}: {len(line)} chars | {len(line.split())} words")
for needle, label in (("\u2014", "em dash"), ("\u2013", "en dash"), ("!", "exclamation mark"),
                      ("http", "link"), ("www.", "link"), ("@", "at sign")):
    if needle in text:
        print("FOUND:", label)
