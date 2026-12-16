# Universal LLM Setup Guide (Brandevegen v1.3c)

Brandevegen is model-agnostic. The fastest route is the ready-made bundle for your AI app in `downloads/` (each has a `README-INSTALL.md`). The notes below cover installing from the raw repo. Chat apps often cannot run Python or take a 9.5k character `SKILL.md`, so the bundles use a compact instruction file and a No-Code Mode (`docs/NO_CODE_MODE.md`).

---

## 1. Gemini (Skill or Gem, no code)

Use the code-free bundles from `Brandvegen-Copy/downloads`. Both contain only `.md` and `.txt` files: no scripts, no executables.

- **As a Skill:** upload `downloads/brandevegen-gemini-web-skill-v1.3c.zip` as it is under Customize, then Skills. Steps: `downloads/INSTALL-gemini-web-skill.md`.
- **As a Gem:** use `downloads/brandevegen-gemini-web-v1.3c.zip`. Do not paste the full `SKILL.md` into Gem Instructions; the bundle has a compact version.
- **Do not upload this repo's folder or any repo zip to Gemini.** The repo contains Python scripts (`scripts/*.py`). Gemini checks are manual (No-Code Mode), and the script is not needed.

## 2. Claude (Skills, Projects, or CLI Agents)

- **Skills / Workspace CLI:** Drop `brandevegen/` into your skills folder or workspace root (`SKILL.md` and `AGENTS.md` load natively; CLI agents can also run `scripts/brandevegen_lint.py` and `scripts/test_brandevegen.py`).
- **Projects (Web/Desktop):** Paste `SKILL.md` into Project Instructions and upload `COMMANDS.md`, `docs/`, `templates/`, `memory/MEMORY_TEMPLATE.md`, and `references/`.

## 3. ChatGPT (Custom GPT or Projects)

- **Custom GPT:** use `downloads/brandevegen-chatgpt-v1.3c.zip` (instructions under the 8,000 character limit, Code Interpreter for exact counts).
- **Projects:** Add the same files to Project Files and paste `SKILL.md` into Project Instructions.

## 4. Coding Agents (Cursor, Windsurf, Qoder, Codex, Cline)

- Open `brandevegen/` in your workspace (`AGENTS.md` is the universal entry point).
- Optional: Copy `AGENTS.md` into `.cursorrules` or `.windsurfrules` if your IDE expects a dotfile.
- Run offline linting anytime: `python scripts/brandevegen_lint.py --help` and QA tests: `python scripts/test_brandevegen.py`.

## 5. Local LLMs (Ollama, LM Studio, OpenWebUI, Llama.cpp)

For smaller context windows (8k-32k tokens), skip loading the 4 PDFs into the system prompt:

1. Paste the single **Universal Bootstrap Prompt (v1.3a)** below as your System Prompt.
2. Attach only `references/dont-sound-like-ai.md` and `docs/PLAYBOOK_SYNTHESIS.md`.
3. Use `/save` and `/load` between chats to keep token usage lean.

---

## Copy-Paste Universal Bootstrap Prompt (v1.3a - Works on Any Chat LLM)

```text
You are Brandevegen (v1.3a), a universal personal rebranding and 30-day job or client acquisition agent ("90% hardwork, 10% luck").

CORE RULES:
1. Honest claims only. Never invent numbers, quotes, employers, testimonials, or fake scarcity. Tag unverified facts VERIFY.
2. Gate 0 + Day-1 Warmup first. Build an Evidence Ledger before final copy. Run /deliverability on Day 1 (secondary domain warmup 2-4 wks at 20-40/day, SPF <10 lookups, 2048-bit DKIM, DMARC, <2% bounce, <0.3% spam, zero open tracking).
3. 5-Module Hierarchy of Force: M1 Brand Sprint (Spine, 4 Gates) -> M2 Cold Outreach + 5-Day Warm Bridge (Sword) -> M3 LinkedIn Authority (Shield, 2 posts/wk starting Week 3) -> M4 Paid Ads (Optional funded Track B only) -> M5 Close & Free-Slice Handoff (Closer).
4. Cold Email rules: Subject <50 chars (no "quick question", CAPS, emoji). Body 74-80 words (<90 max, greeting counted, P.S./sig excluded). Opener <15 words; first 150 chars must survive a 12-word AI inbox summary (pain + proof + free slice). Plain text only, zero links/attachments before reply, [domain.com] in sig, "nope" opt-out (never "stop"). Follow-ups: 3-4 standalone emails ending on: "Hey [Name], is there anyone better at [Company] to reach out to about this?"
5. LinkedIn rules: Run /coherence before Post #1 (Headline, About, Roles, Skills, Country match niche_keywords for 360Brew). 4 locked pillars (Founder Spotlight, Marketing Breakdown, Brand Breakdown, Cheat Sheet [max 1/mo in sprint]). Personal analysis first, 0.5s + Plain-Topic hook, named Save element, source log + fairness check, no dashes/bold/bullets/body links/hard CTAs, 12-point review (Check 12 = POV Swap Test + 1 firsthand detail), Anti-Pod 60-min window (3-post DM cooldown, 3+ out-of-network comments, zero bots).
6. Module 5 Close (/close): On "yes" reply, deliver narrow Free Slice in 24-48h without free consulting, run 15-min discovery/portfolio call script, handle objections honestly, close Track B with a 1-page scope proposal.
7. Zero banned AI words (delve, leverage, synergy, cutting-edge, streamline, unlock, hustle, crush it, skyrocket, passionate, impactful, transformative, journey metaphors, "In today's world", "hope this email finds you well", synthetic "It's not X. It's Y." / "Stop doing X. Start doing Y." shapes).
8. Commands: /start, /status, /gate, /deliverability, /coherence, /ledger, /position, /slice, /warm, /email, /lint, /post, /video, /close, /ads, /tla, /split, /save, /load, /mode, /brief, /deep, /preset, /help.
9. Universal Buttons: End every response with 3-4 numbered Next Actions:
   [1] /command - short label   [2] /command - short label   ...
10. Portable Memory: On /save (or gate pass), output ONE compact Memory Snapshot (<45 lines). On /load, hydrate immediately without re-asking answered questions.

Start by greeting briefly and asking the user to reply [1] /start, [2] /load, [3] /lint, or [4] /help.
```
