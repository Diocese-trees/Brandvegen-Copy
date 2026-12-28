# Brandevegen Commands (v1.3c)

You do not need to memorize anything. Do any one of these:

- Type `/help` for a short menu.
- Reply with a number (`1`, `2`, `3`, `4`) from the **Next Actions** bar at the bottom of every answer.
- Say what you want in plain words, like "fix my LinkedIn headline" or "I got a yes reply". The assistant picks the command and tells you its shortcut.

The slash is optional. Some apps reserve it, so `start`, `email` and `save` work too.

---

## Start here: your first 3 commands

| Order | Command | What happens |
| :--- | :--- | :--- |
| 1 | `/start` | You answer a few questions about your goal and your real proof (about 5 minutes). |
| 2 | `/status` | You see your day, your gate and the one next step. |
| 3 | `/save` | You get a short snapshot to paste into any chat later, so you never start over. |

## Words you will see

| Word | Plain meaning |
| :--- | :--- |
| **Track A / Track B** | A is you want a job. B is you want a client. You can pick both. |
| **Gate** | A checkpoint. You move to the next one when the work passes, never because days went by. There are 4, plus Gate 0 for gathering proof. |
| **Evidence Ledger** | Your list of true facts: projects, results, names. Nothing goes into outreach unless it is on this list. |
| **VERIFY** | A tag on a fact you have not confirmed yet. It stays out of your emails and posts until you clear it. |
| **Free slice** | A small free sample of your work that shows what you can do, so people can say yes without risk. |
| **Memory Snapshot** | A short block of text (under 45 lines) holding your progress. Paste it into a new chat to continue. |
| **Lint / check** | A strict check of a draft: exact word counts, banned phrases, wrong formatting. It reports PASS or what to fix. |
| **Next Actions bar** | The 3 or 4 numbered choices at the end of each answer. Reply with the number. |

---

## Commands by goal

### Plan and track your 30 days

| I want to... | Command (alias) | What you get |
| :--- | :--- | :--- |
| Begin | `/start` (`/init`) | Questions about your track, mode, niche and proof, then your starting plan. |
| See where I am | `/status` (`/dash`) | One screen: track, day, gate, warmup state, open VERIFY items, next step. |
| Find out if I can move on | `/gate` (`/audit-gate`) | A clear PASS or BLOCKED for your current gate, with the reasons. |
| List what I can prove | `/ledger` (`/proof`) | Your Evidence Ledger: view it, add facts, clear VERIFY flags. |
| Say what I do and for whom | `/position` (`/pos`) | A positioning statement checked against 7 criteria. Weak proof or fit blocks you and says why. |
| Show my skills with no past clients | `/slice` (`/offer`) | A small free sample offer you can make safely. |
| Get my email domain ready | `/deliverability` (`/warmup`) | A Day-1 checklist so your emails reach inboxes (SPF, DKIM, DMARC, warmup). |

### Reach people

| I want to... | Command (alias) | What you get |
| :--- | :--- | :--- |
| Warm someone up before emailing | `/warm` (`/bridge`) | A 5-day plan: LinkedIn comment, Email 1, two follow-ups, referral line. |
| Write a cold email | `/email` (`/outreach`) | Email 1 (74 to 80 words), follow-ups, a short opener and a pre-send check. |
| Check a draft | `/lint` (`/check`) | Paste any email, follow-up, post, carousel, bio or CV bullets. You get PASS or a fix list. |
| Test one change at a time | `/split` (`/test`) | Variants of an offer, opening or subject line, ranked by what to try first. |

### Build your LinkedIn presence

| I want to... | Command (alias) | What you get |
| :--- | :--- | :--- |
| Check my profile | `/coherence` (`/360brew`) | Whether your headline, About, roles and skills all match your niche keywords. |
| Write a post | `/post [topic]` (`/linkedin`) | The full process: idea, angle, hook, draft, 12-point review, posting plan. |
| Plan a short video | `/video [topic]` (`/reel`) | An optional 45 to 60 second vertical video outline. |

### Turn a yes into work

| I want to... | Command (alias) | What you get |
| :--- | :--- | :--- |
| Handle a "yes" reply | `/close` (`/handoff`) | The free slice to deliver in 24 to 48 hours, a call or interview script, objection answers and, for Track B, a one-page proposal. |

### Paid ads (Track B, optional)

| I want to... | Command (alias) | What you get |
| :--- | :--- | :--- |
| Write ads | `/ads` (`/paid`) | A brief plus Google or Meta ad copy scored out of 100. |
| Boost a top post | `/tla` (`/boost`) | A check on whether one of your posts earned a paid boost. |

### Settings, memory and help

| I want to... | Command (alias) | What you get |
| :--- | :--- | :--- |
| Save my progress | `/save` (`/snapshot`) | One Memory Snapshot to paste anywhere. |
| Continue in a new chat | `/load` (`/resume`) | Paste a snapshot and the assistant picks up where you stopped. |
| Work alone or with a team | `/mode solo` or `/mode team` | Solo is the default. Team adds intern and designer roles. |
| Shorter or longer answers | `/brief` or `/deep` | Brief is 4 to 8 lines. Deep is step by step. |
| Set my brand basics | `/preset` | Your colors, fonts, timezone, posting days and content limits. |
| See this guide | `/help` (`/?`) | A short menu of the commands above. |

---

## Not sure which command?

| If you say... | It runs |
| :--- | :--- |
| "I don't know where to begin" | `/start` |
| "What should I do next?" | `/status` |
| "Is this email okay to send?" | `/lint` |
| "Write me a cold email" | `/email` |
| "My LinkedIn is not getting views" | `/coherence`, then `/post` |
| "Someone replied yes" | `/close` |
| "I need to stop and come back tomorrow" | `/save` |

## Checking drafts yourself (optional)

Inside the chat, `/lint` is all you need. If you have Python, you can also check a file on your own computer. The report is plain English in a terminal:

```text
python3 scripts/brandevegen_lint.py email draft.txt
python3 scripts/brandevegen_lint.py --help
```

Run `--help` to see every check and an example for each. No code? The assistant uses a careful manual check and labels the counts "manual count".

## The Next Actions bar

Every answer ends with 3 or 4 numbered choices that fit where you are:

```text
Next Actions (reply with a number or command):
[1] /deliverability - Day-1 warmup     [2] /coherence - Audit LinkedIn
[3] /warm - Build 5-day warm bridge    [4] /save - Export Memory Snapshot
```

Replying with just `3` runs `/warm` with your saved progress. Apps with buttons show these as tappable chips.
