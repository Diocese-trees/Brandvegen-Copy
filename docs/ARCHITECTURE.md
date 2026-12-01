# Brandevegen Architecture Guide (v1.3b)

Brandevegen turns four playbooks (brand method, cold email, LinkedIn content, paid copy) into one model-agnostic repository. The governing rule is 90% hard work, 10% luck.

## Three audiences, one design

| Audience | What they use | Why it works |
| :--- | :--- | :--- |
| Human operator | `README.md`, `templates/working-templates.md` | Fill-in templates, plain language |
| Frontier LLM | `SKILL.md`, `COMMANDS.md`, docs on demand | State machine with evidence gates and channel guardrails |
| Small local model | `SKILL.md` plus one template, and the linter | Counting and regex checks run in code, not in the model |

## Hierarchy of force

| Module | Role | Gate rule |
| :--- | :--- | :--- |
| 1 Brand Sprint | Spine | 4 gates: Discover, Define, Develop, Deploy. Weak credibility or fit blocks progress. |
| 2 Cold Outreach | Sword | Email 1 at 74-80 words, plain text, one pain, one proof, one ask, then 3-4 same-thread follow-ups. |
| 3 LinkedIn Authority | Shield | 2 posts a week from Week 3, 4 pillars, 13 stages, 12-point review. |
| 4 Paid Copy Lab | Optional | Track B with a budget only, after organic validation. |
| 5 Close | Conversion | Free slice in 24-48h, 15-minute call, honest objections, 1-page proposal. |

## Evidence tiers

Every claim maps to a tier: 1 behavioral proof, 2 verified customer or manager statement, 3 dated secondary research, 4 competitor signal, 5 stakeholder belief, 6 untested hypothesis. Tiers 5 and 6 are never stated as fact. Unverified items carry `VERIFY`. Beginners without metrics lead with a free slice.

## Deliverability and AI inbox rules

- Start warmup on Day 1 (2-4 weeks, 20-40 sends per inbox per day).
- SPF under 10 lookups, 2048-bit DKIM, DMARC, bounce under 2%, spam under 0.3% (target 0.1%), no open tracking.
- Compression test: the first 150 characters keep pain, proof and free slice. Opening sentence under 15 words.

## LinkedIn rules

- Run `/coherence` before Post 1 so Headline, About, roles, skills and country match `niche_keywords`.
- Check 12 (POV swap test): if swapping your name for a peer's leaves a sentence true, rewrite it.
- Anti-pod window: 3-post DM cooldown, 10 substantive comments including at least 3 out-of-network, no automation.

## Version history

| Version | Change |
| :--- | :--- |
| 1.0 | Merged three playbooks into Track A (job) and Track B (client) |
| 1.1 | Added the 13-stage LinkedIn engine and Solo Mode |
| 1.2 | Model-agnostic layer: `AGENTS.md`, slash commands, memory snapshot, offline linter |
| 1.3 | 10 readiness upgrades: warmup, AI summary test, 360Brew, anti-pod, Module 5 |
| 1.3a | Hardened linter and 19-test suite |
| 1.3b | Leaner `SKILL.md`, `followup` lint, structural email warnings, 25 tests |

## Tooling reference

```text
python scripts/test_brandevegen.py
python scripts/brandevegen_lint.py email draft.txt
python scripts/brandevegen_lint.py followup reply.txt --final
python scripts/brandevegen_lint.py ai-summary draft.txt
python scripts/brandevegen_lint.py linkedin post.txt
python scripts/brandevegen_lint.py carousel slides.json
python scripts/brandevegen_lint.py coherence post.txt memory/state.json
python scripts/brandevegen_lint.py google-rsa rsa.json
python scripts/brandevegen_lint.py rubric scores.json
python scripts/brandevegen_lint.py state memory/state.json
```
Use `-` as the file to read from stdin.
