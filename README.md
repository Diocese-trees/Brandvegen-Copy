# Brandevegen (v1.3c)

**Goal:** Get a job or land a client in 30 days.

**Rule:** 90% hard work, 10% luck.

This is the latest version (v1.3c) and the working source for every other build. It holds ready-made downloads for each AI app in `downloads/`, a leaner `SKILL.md`, a follow-up linter and a No-Code Mode for apps that cannot run Python. The same version is mirrored in the `Brandvegen` repo, and the Claude build is in `Brandvegen-Claudette`. Older versions are archived, see [docs/VERSIONS.md](docs/VERSIONS.md).

Brandevegen is a 30-day rebranding and outreach guide run through an AI assistant. It helps you list real proof, write short plain-text emails, post useful LinkedIn updates, and check every draft with a local script before you send it.

Read [DISCLAIMER.md](DISCLAIMER.md) before you start, and see [FAQ.md](FAQ.md) for common questions.

## Pick your track

| Area | Track A: Get a job | Track B: Land a client |
| --- | --- | --- |
| **Target** | Hiring managers, founders, team leads, recruiters | Business owners, agency founders, department heads |
| **Offer** | Clear skills backed by real work | Clear service plus a small free sample |
| **Proof** | Projects, repos, case notes, real work | Past work or a small free sample with clear limits |
| **Next step** | Interview invite or referral | Reply, free sample, then paid scope |

## How the 30 days work

1. **Days 1 to 7, Discover:** list real skills, finished work and gaps. Start domain warmup on Day 1.
2. **Days 8 to 14, Define:** pick one target group, write positioning, tie every claim to proof, and make your LinkedIn profile match your topic.
3. **Days 15 to 21, Develop:** update your resume, portfolio or service page, and publish your first two proof posts.
4. **Days 22 to 30, Deploy:** send plain-text outreach, follow up cleanly, post twice a week, and close real conversations.

Move forward when each gate is checked, not because a date passed.

## Quick start: 3 commands

1. `/start` - answer a few questions about your goal and your real proof (about 5 minutes).
2. `/status` - see your day, your gate and the one next step.
3. `/save` - get a snapshot to paste into any chat, so you never start over.

Stuck? Type `/help`, reply with a number from the **Next Actions** bar, or say what you want in plain words. [COMMANDS.md](COMMANDS.md) lists every command by goal, with a one-line meaning for each term (gate, `VERIFY`, free slice, snapshot).

## Step-by-step guide

### Step 1. Download the build for your AI

Each zip in [`downloads/`](downloads/) has a `README-INSTALL.md` with the exact steps.

| Your AI | Download | Exact counts |
| --- | --- | --- |
| Claude (app, claude.ai, Claude Code) | [brandevegen-claude-v1.3c.skill](downloads/brandevegen-claude-v1.3c.skill) | Yes, terminal in Claude Code |
| Gemini web Skill (no code) | [brandevegen-gemini-web-skill-v1.3c.zip](downloads/brandevegen-gemini-web-skill-v1.3c.zip) ([steps](downloads/INSTALL-gemini-web-skill.md)) | Manual only |
| Gemini web Gem (no code) | [brandevegen-gemini-web-v1.3c.zip](downloads/brandevegen-gemini-web-v1.3c.zip) | Manual only |
| ChatGPT (Custom GPT or Project) | [brandevegen-chatgpt-v1.3c.zip](downloads/brandevegen-chatgpt-v1.3c.zip) | Yes, with Code Interpreter |
| Google Antigravity | [brandevegen-antigravity-v1.3c.zip](downloads/brandevegen-antigravity-v1.3c.zip) | Yes, terminal |
| Cursor | [brandevegen-cursor-v1.3c.zip](downloads/brandevegen-cursor-v1.3c.zip) | Yes, terminal |
| Windsurf | [brandevegen-windsurf-v1.3c.zip](downloads/brandevegen-windsurf-v1.3c.zip) | Yes, terminal |
| Codex, Cline, Qoder (AGENTS.md) | [brandevegen-agents-md-v1.3c.zip](downloads/brandevegen-agents-md-v1.3c.zip) | Yes, terminal |
| Local models (Ollama, LM Studio) | [brandevegen-local-llm-v1.3c.zip](downloads/brandevegen-local-llm-v1.3c.zip) | Run the script yourself |
| Any other chat app | [brandevegen-generic-chat-v1.3c.zip](downloads/brandevegen-generic-chat-v1.3c.zip) | Run the script yourself |

The Claude skill is also published, with its own README, in the `Brandvegen-Claudette` repo.

**Quickest start:** Gemini web or ChatGPT. For the Gemini Skill, upload the zip as it is (do not unzip) under Customize, then Skills. For the Gem or ChatGPT, unzip, paste one text file into the instructions box, upload the knowledge files, and type `/start`.

**Working from the repo instead:** clone this repo, open it in a coding agent (`AGENTS.md` is the entry point), and type `/start`.

**No Python? No problem.** Chat apps often cannot run scripts. Every bundle includes No-Code Mode (`docs/NO_CODE_MODE.md`): the assistant counts carefully by hand, leaves a safety margin and labels every count "manual count". Run the linter yourself when you want exact numbers (see "Check your drafts").

### Step 2. Run `/start`

The assistant asks for your track (A, B or both), mode (Solo is the default), target role or niche, real projects, 3 to 5 niche keywords, timezone and limits. Answer with facts only. If you do not know something, say so and it will be tagged `VERIFY`.

### Step 3. Start domain warmup on Day 1 (cold email only)

Run `/deliverability`. If you will email from a secondary domain, warmup needs 2 to 4 weeks, so it starts now, not in Week 4. Skip this step if you will not send cold email.

### Step 4. Build your Evidence Ledger (Gate 0 and Gate 1)

Run `/ledger` to list what you can prove: shipped projects, results with sources, named references. Anything you cannot source stays flagged `VERIFY` and cannot appear in outreach.

### Step 5. Write your positioning (Gate 2)

Run `/position`. It drafts a statement and checks it against 7 criteria. If credibility or fit is weak, it blocks you and tells you what to fix. With no proof yet, run `/slice` to design a small free sample.

### Step 6. Match your profile to your topic, then post

Run `/coherence` to check that your headline, About section, roles, skills and country match your niche keywords. Then run `/post [topic]` for each post. Aim for two posts a week from Week 3.

### Step 7. Send outreach (Gate 4)

Run `/warm` for a 5-day sequence: a LinkedIn comment on Day 1, Email 1 on Day 3, follow-ups on Days 5 and 7, and a referral line on Day 9. Draft emails with `/email`. Always lint before sending (see "Check your drafts").

### Step 8. Close replies

When someone says "yes", run `/close`. It guides a 24 to 48 hour free slice, a 15-minute call or interview script, honest objection answers and, for Track B, a one-page scope.

### Step 9. Save and resume

Run `/save` after each gate to get a short Memory Snapshot. Paste it with `/load` in any new chat or any other AI to continue without repeating yourself.

## Sample prompts

Copy these and replace the details with your own facts.

**Start a sprint**
```
/start
Track A. I am a data analyst with 4 years in retail. I want a junior analytics engineer role at a fintech. Solo mode. Timezone UTC+1.
```

**Build proof from nothing**
```
/slice
Track B. I am a freelance brand designer with no case studies. My buyers are owners of 5 to 20 person cafes. Design a free sample I can deliver in 48 hours.
```

**Write a cold email**
```
/email
Track B. Target: the owner of a 12 person bakery. Pain: customers cannot find opening hours on Google. Proof: I fixed my own cousin's cafe listing and have the before and after screenshots. Free offer: a one-page listing fix list.
```

**Lint a draft**
```
/lint
Subject: Opening hours on Google
Hey Sam, ... (paste your draft)
```

**Fix a LinkedIn profile**
```
/coherence
My niche keywords: analytics engineering, dbt, SQL, fintech. Headline: "Data person who likes numbers". About: (paste). Roles: (paste).
```

**Plan a post**
```
/post How I cut a 40 minute report to 3 minutes with one dbt model
```

**Warm up a priority target**
```
/warm
Target: Priya Nair, Head of Data at Northgate Pay. She posted about late invoices last week. Track A.
```

**Handle a yes reply**
```
/close
Track B. A bakery owner replied "yes" to my email. Here is the thread: (paste). What do I send in the next 48 hours?
```

**Check where you are**
```
/status
```

**Resume in another chat**
```
/load
(paste your Memory Snapshot)
```

You can also write plain sentences, such as "my cold email feels too long". The assistant picks the right command and shows the shortcut at the end.

## Check your drafts

Run the linter before you send or publish. It counts words and characters exactly, so you do not have to trust a model's count. In a terminal it prints a plain report (PASS, what to fix, what to look at). Run `python3 scripts/brandevegen_lint.py --help` to see every check with an example. It needs Python 3.6 or newer and no packages. Use `python3`, or `python` or `py` on Windows.

```
python scripts/brandevegen_lint.py email draft.txt
python scripts/brandevegen_lint.py followup reply.txt
python scripts/brandevegen_lint.py linkedin post.txt
python scripts/brandevegen_lint.py state memory/state.json
```

Use `-` in place of the file name to read from stdin. Cold email limits: 74 to 80 words for Email 1 (under 90 max), no links or attachments until they reply, and no dashes, bold or bullets.

## Core rules

- **Real facts only.** Never invent numbers, client wins, quotes or fake urgency.
- **Short cold emails.** Plain text, one pain, one proof, one low-friction ask.
- **Simple follow-ups.** 3 to 4 follow-ups every other working day in the same thread, ending with a short referral line.
- **Plain language.** Cut stiff buzzwords and hype. The linter flags them.

## Repo layout

```
brandevegen/
├── README.md
├── FAQ.md
├── DISCLAIMER.md
├── CHANGELOG.md
├── SKILL.md
├── AGENTS.md
├── COMMANDS.md
├── adapters/
├── builds/             # source text for the per-AI bundles
├── downloads/          # ready downloads: one per AI app (Claude, Gemini, ChatGPT, Antigravity...), plus SHA256SUMS.txt
├── claude-overlay/     # files that only the Claude build uses
├── docs/               # includes ARCHITECTURE.md, MAINTENANCE.md and VERSIONS.md
├── memory/
├── references/
├── scripts/            # linter, tests, build_claude.py, build_downloads.py
└── templates/
```

## Honest note

A 30-day plan gives you structure, real proof and steady outreach. It cannot guarantee a job offer or a paying client. Your effort and proof do the heavy lifting. Timing and budgets still play a role.

## Credits

Brandevegen is created on documents built by Muhammad Ali in partnership with Tooba Sheikh for Advegen.

Brandevegen was curated, named, titled and built by Abdul Hadi using Gemini, Grit, Claude, Delphi and Advegen's data.

It draws on the Advegen playbooks: 30-Day Brand Building Method, Cold Email Copy Playbook, LinkedIn Content Execution Playbook and Copywriting Playbook (PDFs in `references/`). Not affiliated with LinkedIn, Google, Meta, Microsoft, OpenAI or Anthropic.
