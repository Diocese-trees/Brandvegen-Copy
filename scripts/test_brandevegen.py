#!/usr/bin/env python3
"""
Brandevegen v1.3a Automated Stress-Test & Repo QA Suite
Run from repo root: python scripts/test_brandevegen.py
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINT = ROOT / "scripts" / "brandevegen_lint.py"


def run_cli(args, stdin_text=None):
    res = subprocess.run(
        [sys.executable, str(LINT)] + args,
        input=stdin_text,
        capture_output=True,
        text=True,
    )
    data = json.loads(res.stdout) if res.stdout.strip().startswith("{") else {}
    return res.returncode, data, res.stderr


def run_raw(args):
    res = subprocess.run([sys.executable, str(ROOT / args[0])] + args[1:], capture_output=True, text=True)
    return res.returncode, res.stdout.strip(), res.stderr


def main():
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"[PASS] {name}")
        else:
            failed += 1
            print(f"[FAIL] {name} -> {detail}")

    # 1. Repo files & PDFs exist
    required_files = [
        "README.md", "SKILL.md", "AGENTS.md", "COMMANDS.md", ".gitignore",
        "adapters/UNIVERSAL_SETUP.md", "memory/MEMORY_TEMPLATE.md", "memory/state.json",
        "scripts/brandevegen_lint.py", "scripts/test_brandevegen.py",
        "docs/RESEARCH_DRAFT.md", "FAQ.md", "DISCLAIMER.md", "docs/MAINTENANCE.md", "docs/VERSIONS.md", "SECURITY.md", "docs/BRAND_KIT.md", "docs/NO_CODE_MODE.md", "scripts/build_downloads.py", "builds/core.md", "downloads/README.md", "references/Advegen-Brand-Kit.pdf", "scripts/build_claude.py", "docs/PLAYBOOK_SYNTHESIS.md", "docs/V1_3_2027_UPGRADES.md",
        "templates/working-templates.md", "references/dont-sound-like-ai.md",
        "references/Advegen-30-Day-Brand-Building-Method.pdf",
        "references/The-Cold-Email-Copy-Playbook.pdf",
        "references/Advegen-Copywriting-Playbook.pdf",
        "references/LinkedIn-Content-Execution-Playbook-v2.4.pdf",
    ]
    missing = [f for f in required_files if not (ROOT / f).exists()]
    check("All required repo files exist", not missing, f"Missing: {missing}")

    # 2. Zero em/en dashes across all Markdown docs & zero legacy brand leaks
    md_files = list(ROOT.rglob("*.md"))
    dash_leaks = [str(p.relative_to(ROOT)) for p in md_files if ("\u2014" in p.read_text(encoding="utf-8") or "\u2013" in p.read_text(encoding="utf-8"))]
    check("Zero em/en dashes across all Markdown files", not dash_leaks, f"Found in: {dash_leaks}")

    legacy_leaks = [str(p.relative_to(ROOT)) for p in md_files if "emplowise" in p.read_text(encoding="utf-8").lower()]
    check("Zero legacy brand mentions across all Markdown files", not legacy_leaks, f"Found in: {legacy_leaks}")

    # 3. SKILL.md under 500 lines & valid frontmatter
    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    check("SKILL.md under 500 lines", len(skill_text.splitlines()) < 500, f"{len(skill_text.splitlines())} lines")
    check("SKILL.md starts with valid YAML frontmatter", skill_text.startswith("---\nname: brandevegen\ndescription:"))

    # 4. README.md zero banned AI words
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
    sys.path.insert(0, str(ROOT / "scripts"))
    import brandevegen_lint as bl
    w_hits, _, p_hits, s_hits = bl.find_banned_terms(readme_text)
    check("README.md has zero banned AI words/phrases/shapes", not (w_hits or p_hits or s_hits), f"w={w_hits}, p={p_hits}, s={s_hits}")

    # Follow-up linter
    good_fu = "Hey Sam, sent a note Tuesday about your 14 day invoice lag. Still happy to audit one invoice flow for free. Reply with yes and I will send it."
    rc, out, _ = run_cli(["followup", "-"], good_fu)
    check("followup passes a short clean reply", rc == 0 and out.get("status") == "PASS", out)
    rc, out, _ = run_cli(["followup", "-"], "word " * 80)
    check("followup fails when not shorter than Email 1", rc == 1, out)
    rc, out, _ = run_cli(["followup", "-", "--final"], good_fu)
    check("followup --final requires referral line", rc == 1 and any("referral" in i for i in out.get("issues", [])), out)
    rc, out, _ = run_cli(["followup", "-", "--final"], "Hey Sam, is there anyone better at Northgate to reach out to about this?")
    check("followup --final passes with referral line", rc == 0, out)

    # State validator robustness
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        bad = json.loads((ROOT / "memory" / "state.json").read_text(encoding="utf-8"))
        bad["deliverability"]["bounce_rate_pct"] = "2%"
        json.dump(bad, tf)
    rc, out, _ = run_cli(["state", tf.name])
    check("state validator reports non-numeric bounce rate instead of crashing", rc == 1 and any("number" in i for i in out.get("issues", [])), out)
    os.unlink(tf.name)

    # Email structural warnings
    rc, out, _ = run_cli(["email", "-"], "Subject: Invoice lag\n\nHey Sam, do invoices at Northgate take 14 days to clear?\n\nBest,\nAlex")
    check("email warns on missing ask, signature domain and opt-out", any("ask" in w for w in out.get("warnings", [])) and any("opt-out" in w for w in out.get("warnings", [])), out)

    # Ease of use: plain report, friendly errors, readable help, plain-language command guide
    good = "Subject: Invoice lag\n\nHey Sam, do invoices at Northgate take 14 days to clear?\n\nBest,\nAlex"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as tf:
        tf.write(good)
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "email", tf.name, "--plain"])
    check("--plain prints a readable verdict, not JSON", o.startswith(("PASS", "NOT READY")) and "{" not in o and "Next:" in o, o[:200])
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "email", tf.name])
    check("piped output stays JSON by default", o.startswith("{"), o[:80])
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "email", tf.name, "--json"])
    check("--json forces JSON", o.startswith("{"), o[:80])
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "emial", tf.name, "--plain"])
    check("typo in mode suggests the right one", rc == 2 and "Did you mean 'email'" in o, o)
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", tf.name, "--plain"])
    check("file given without a mode explains what to type", rc == 2 and "brandevegen_lint.py email" in o, o)
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "email", "--plain"])
    check("missing file gets a how-to message", rc == 2 and "Which file?" in o, o)
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "email", "no-such-file.txt", "--plain"])
    check("unreadable file gets a plain message", rc == 2 and "Could not open" in o and "Traceback" not in (o + e), o)
    os.unlink(tf.name)
    rc, o, e = run_raw(["scripts/brandevegen_lint.py", "--help"])
    check("--help lists every mode with an example", all(m in o for m in ("email", "followup", "ai-summary", "linkedin", "carousel", "coherence", "google-rsa", "rubric", "state")) and "examples:" in o and "Exit code" in o, o[-300:])
    cmds = (ROOT / "COMMANDS.md").read_text(encoding="utf-8")
    check("COMMANDS.md opens with a 3-command quick start and a word list", "Start here: your first 3 commands" in cmds and "Words you will see" in cmds and "Not sure which command?" in cmds)
    core_cmds = re.search(r"Commands: ([^\n]*)\. Full table", (ROOT / "builds" / "core.md").read_text(encoding="utf-8")).group(1).split()
    check("every command in the compact core is explained in COMMANDS.md", all(c in cmds for c in core_cmds), [c for c in core_cmds if c not in cmds])

    # Input robustness: BOM, CRLF, curly quotes, Windows-1252
    win_email = ("\ufeffSubject: Invoice lag at Northgate\r\n\r\nHey Sam, in today\u2019s world do invoices at Northgate take 14 days to clear?\r\n\r\n"
                 "I will send a one page audit free. Reply with \u201cyes\u201d.\r\n\r\nAlex\r\n[alexdesign.co]\r\nP.S. Not relevant? Reply \u201cnope\u201d.\r\n")
    with tempfile.TemporaryDirectory() as td:
        f_utf = Path(td) / "bom.txt"
        f_utf.write_bytes(win_email.encode("utf-8"))
        rc, out, _ = run_cli(["email", str(f_utf)])
        check("linter flags a curly-apostrophe banned phrase (BOM + CRLF file)", rc == 1 and any("today's world" in i for i in out.get("issues", [])), out)
        f_win = Path(td) / "cp1252.txt"
        f_win.write_bytes(win_email.replace("\ufeff", "").encode("cp1252"))
        rc, out, _ = run_cli(["email", str(f_win)])
        check("linter reads a Windows-1252 file instead of failing", out.get("mode") == "cold_email" and any("today's world" in i for i in out.get("issues", [])), out)
        f_state = Path(td) / "state_bom.json"
        f_state.write_bytes(b"\xef\xbb\xbf" + (ROOT / "memory" / "state.json").read_bytes())
        rc, out, _ = run_cli(["state", str(f_state)])
        check("state.json saved with a BOM still validates", rc == 0, out)
    rc, out, _ = run_cli(["email", "-"], win_email)
    check("stdin input with BOM and curly quotes is normalized", rc == 1 and any("today's world" in i for i in out.get("issues", [])), out)

    # Skill front matter must be safe YAML (an unquoted ': ' in a description breaks Gemini and others)
    for fm_path in [ROOT / "SKILL.md"]:
        m = re.match(r"---\n(.*?)\n---", fm_path.read_text(encoding="utf-8"), re.S)
        bad_lines = [ln for ln in (m.group(1).splitlines() if m else ["no front matter"])
                     if ln.partition(": ")[2] and not ln.partition(": ")[2].startswith(('"', "'")) and (": " in ln.partition(": ")[2] or " #" in ln.partition(": ")[2])]
        check(f"{fm_path.name} front matter is valid YAML (no bare ': ' in values)", m is not None and not bad_lines, bad_lines)

    # Security and robustness: malformed JSON must fail cleanly, never with a traceback
    odd = ["[]", "null", '"x"', "5", "not json", "", "[" * 5000 + "]" * 5000, '{"profile": [], "deliverability": "x", "linkedin": 5}']
    crashed = []
    for mode in ("carousel", "google-rsa", "rubric", "state"):
        for payload in odd:
            res = subprocess.run([sys.executable, str(LINT), mode, "-"], input=payload, capture_output=True, text=True)
            if "Traceback" in res.stderr or not res.stdout.strip().startswith("{"):
                crashed.append((mode, payload[:12]))
    check("JSON modes never crash on malformed or oddly shaped input", not crashed, crashed)
    res = subprocess.run([sys.executable, str(LINT), "email", "-"], input="a " * 1_500_000, capture_output=True, text=True)
    check("oversized input is refused cleanly", res.returncode == 2 and "larger than" in res.stdout, res.stdout[:120])
    src = LINT.read_text(encoding="utf-8")
    check("linter has no command execution or network imports", not re.search(r"\b(subprocess|socket|urllib|requests|os\.system|eval\(|exec\()", src))
    gi = (ROOT / ".gitignore").read_text(encoding="utf-8")
    check(".gitignore keeps personal state and keys out of git", all(x in gi.splitlines() for x in ("memory/my-state.json", ".env")), gi)
    rc, o, e = run_raw(["scripts/build_claude.py", str(ROOT)])
    check("build_claude.py refuses to build inside the source repo", rc != 0 and "Refusing" in (o + e), o + e)

    # Per-LLM bundles
    rc, out_txt, err_txt = run_raw(["scripts/build_downloads.py", "--check"])
    check("download bundles build within host limits", rc == 0 and out_txt.startswith("OK"), out_txt + err_txt)
    import zipfile as _zf
    for t_name in ("gemini-web-skill", "gemini-web", "chatgpt", "antigravity", "cursor", "windsurf", "agents-md", "local-llm", "generic-chat"):
        matches = list((ROOT / "downloads").glob(f"brandevegen-{t_name}-v*.zip"))
        check(f"downloads/ has a {t_name} bundle", len(matches) == 1, matches)
    cl = list((ROOT / "downloads").glob("brandevegen-claude-v*.skill"))
    check("downloads/ has the Claude .skill", len(cl) == 1, cl)
    if cl:
        with zipfile.ZipFile(cl[0]) as zc:
            check("Claude .skill has brandevegen/SKILL.md", "brandevegen/SKILL.md" in zc.namelist(), zc.namelist()[:5])
        sums = (ROOT / "downloads" / "SHA256SUMS.txt").read_text()
        check("SHA256SUMS lists every download", all(f.name in sums for f in (ROOT / "downloads").glob("brandevegen-*") ), sums[-200:])
    ag = next((ROOT / "downloads").glob("brandevegen-antigravity-v*.zip"))
    with _zf.ZipFile(ag) as z:
        skill_md = z.read(".agents/skills/brandevegen/SKILL.md").decode("utf-8")
    gm = next((ROOT / "downloads").glob("brandevegen-gemini-web-v*.zip"))
    with _zf.ZipFile(gm) as z:
        gnames = z.namelist()
        gtext = " ".join(z.read(n).decode("utf-8") for n in gnames)
    check("gemini-web bundle has no code or data files", not any(n.endswith((".py", ".js", ".sh", ".json")) for n in gnames), gnames)
    check("gemini-web bundle never mentions python or the linter", not re.search(r"python|brandevegen_lint|\.py\b", gtext, re.I))
    gs = next((ROOT / "downloads").glob("brandevegen-gemini-web-skill-v*.zip"))
    with _zf.ZipFile(gs) as z:
        sn = z.namelist()
        stext = " ".join(z.read(n).decode("utf-8") for n in sn)
    check("gemini-web-skill has SKILL.md at the zip root", "SKILL.md" in sn, sn)
    check("gemini-web-skill has no code, data or hidden files", not any(n.endswith((".py", ".js", ".sh", ".json", ".ipynb")) or "/." in n or n.startswith(".") for n in sn), sn)
    check("gemini-web-skill never mentions python or the linter", not re.search(r"python|brandevegen_lint|\.py\b|state\.json", stext, re.I))
    gemini_files = [n for z_path in (gm, gs) for n in _zf.ZipFile(z_path).namelist()]
    check("Gemini bundles contain only .md and .txt files", all(n.endswith((".md", ".txt")) for n in gemini_files), gemini_files)
    exec_bits = [i.filename for z_path in (gm, gs) for i in _zf.ZipFile(z_path).infolist() if (i.external_attr >> 16) & 0o111]
    check("Gemini bundles have no executable file permissions", not exec_bits, exec_bits)
    ug = (ROOT / "adapters" / "UNIVERSAL_SETUP.md").read_text(encoding="utf-8")
    gem_sec = ug.split("## 2.")[0]
    check("setup guide sends Gemini users to the code-free bundles only", "gemini-web-skill" in gem_sec and "Do not upload this repo" in gem_sec and "brandevegen-v1.3a.zip" not in gem_sec, gem_sec[-300:])
    check("gemini-web bundle fits the 10 knowledge file cap", sum(n.startswith("knowledge/") for n in gnames) <= 10, gnames)
    check("antigravity SKILL.md has name and description frontmatter", skill_md.startswith("---\nname: brandevegen\ndescription: "), skill_md[:80])

    # 5. Clean state.json passes validator
    rc, out, _ = run_cli(["state", str(ROOT / "memory" / "state.json")])
    check("memory/state.json passes state schema validator", rc == 0 and out.get("schema_version") == "1.3a", out)

    # 6. Clean cold email passes via stdin ("-") with decimal 1.2% and 2 P.S. lines
    good_email = """Subject: reply rates at northgate

Hey Sarah,

Is your 1.2% reply rate still stuck after 2,000 sends a month? That burns domain reputation and wastes 12 hours a week on dead lists.

I rewrote the outbound sequence for a 10-person studio and replies jumped from 1.2% to 4.8% in three weeks.

Happy to rewrite your first email and send the new version over, for free.

Reply with "yes" and I'll send it over.

Best,
Alex
Copywriter [alexcopy.com]

P.S. If this isn't relevant, reply with "nope" and I won't send you more free stuff.
P.P.S. Liked your breakdown on agency pricing last Tuesday.
"""
    rc, out, _ = run_cli(["email", "-"], stdin_text=good_email)
    check("Clean cold email passes via stdin (decimal + 2 P.S. lines)", rc == 0 and out.get("ps_line_count") == 2 and out.get("first_sentence_words") == 14, out)

    # 7. Adversarial email: bare calendly/www URL, subject emoji, synthetic shapes, 'Kind regards'
    bad_email = """Subject: quick wins \U0001F680

Hey Sarah,

It's not your product. It's your copy. Stop doing cold email. Start doing warm funnels. Book at calendly.com/alex or www.site.com! I just wanted to check in.

Kind regards,
Alex
"""
    rc, out, _ = run_cli(["email", "-"], stdin_text=bad_email)
    issues_joined = " | ".join(out.get("issues", []))
    check(
        "Adversarial email catches bare URL, emoji, synthetic shapes, check in",
        rc == 1 and "emoji" in issues_joined.lower() and "calendly.com/alex" in issues_joined and "Stop doing" in issues_joined and "It's not X" in issues_joined,
        issues_joined,
    )

    # 8. Empty email MUST FAIL
    rc, out, _ = run_cli(["email", "-"], stdin_text="   \n ")
    check("Empty email fails hard", rc == 1 and out.get("status") == "FAIL", out)

    # 9. AI-summary check PASS & FAIL
    rc, out, _ = run_cli(["ai-summary", "-"], stdin_text=good_email)
    check("ai-summary passes on pain-led email", rc == 0 and out.get("status") == "PASS", out)
    rc, out, _ = run_cli(["ai-summary", "-"], stdin_text="Hey Sarah,\n\nMy name is Alex and I am reaching out to introduce our agency.")
    check("ai-summary fails on fluff opener", rc == 1 and out.get("status") == "FAIL", out)

    # 10. Coherence word-boundary check (no 'AI' inside 'email'/'paid'/'daily')
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as sf:
        json.dump({"profile": {"niche_keywords": ["AI", "brand positioning"]}}, sf)
        sf_path = sf.name
    rc, out, _ = run_cli(["coherence", "-", sf_path], stdin_text="I sent an email daily about paid recipes.\nNothing technical here.")
    check("coherence blocks substring false positive ('AI' in 'email'/'paid')", rc == 1 and out.get("matched_keywords") == [], out)
    rc, out, _ = run_cli(["coherence", "-", sf_path], stdin_text="I audited 10 AI tools on their brand positioning this week.\nHere is what broke on page one.")
    check("coherence passes genuine niche_keywords in lines 1-2", rc == 0 and len(out.get("matched_keywords", [])) == 2, out)
    Path(sf_path).unlink(missing_ok=True)

    # 11. Rubric rejects out-of-range (99, -5) and missing criteria
    rc, out, _ = run_cli(["rubric", "-"], stdin_text=json.dumps({"platform": "google", "ratings": {"search_intent_alignment": 99, "offer_clarity": -5}}))
    check("rubric rejects out-of-range & missing criteria", rc == 1 and out.get("launch_ready") is False and out.get("total_score") is None, out)

    # 12. Valid Google rubric computes exact 87.0 Strong
    valid_rubric = {
        "platform": "google",
        "ratings": {
            "search_intent_alignment": 5, "keyword_and_ad_relevance": 4, "value_proposition": 4,
            "headline_variety_and_quality": 4, "description_clarity": 4, "landing_page_alignment": 4,
            "cta_specificity": 5, "trust_and_claim_accuracy": 5, "technical_and_policy_compliance": 5,
            "offer_clarity": 4
        }
    }
    rc, out, _ = run_cli(["rubric", "-"], stdin_text=json.dumps(valid_rubric))
    check("rubric computes exact weighted score 87.0", rc == 0 and out.get("total_score") == 87.0 and out.get("launch_ready") is True, out)

    # 13. Google RSA rejects duplicates, placeholders, empty strings
    bad_rsa = {"headlines": ["Brand Audit", "Brand Audit", "[Service] in [City]", ""], "descriptions": ["Get [service] today."]}
    rc, out, _ = run_cli(["google-rsa", "-"], stdin_text=json.dumps(bad_rsa))
    check("google-rsa rejects duplicates, placeholders, empty headline", rc == 1 and len(out.get("issues", [])) >= 4, out)

    # 14. Carousel rejects bold & URLs inside cover slide
    bad_car = {"slides": ["**Check https://spam.com** " + " ".join(["word"] * 18)] + [" ".join(["word"] * 45)] * 6 + [" ".join(["word"] * 22)]}
    rc, out, _ = run_cli(["carousel", "-"], stdin_text=json.dumps(bad_car))
    check("carousel rejects markdown bold & URLs", rc == 1 and any("URL" in i for i in out.get("issues", [])), out)

    # 15. State validator catches unsafe bounce/spam rates
    bad_state = json.loads((ROOT / "memory" / "state.json").read_text(encoding="utf-8"))
    bad_state["deliverability"]["bounce_rate_pct"] = 3.5
    bad_state["deliverability"]["spam_complaint_pct"] = 0.4
    rc, out, _ = run_cli(["state", "-"], stdin_text=json.dumps(bad_state))
    check("state validator catches >=2% bounce & >=0.3% spam", rc == 1 and len(out.get("issues", [])) == 2, out)

    print(f"\nSUMMARY: {passed} passed, {failed} failed.")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
