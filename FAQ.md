# Brandevegen FAQ

Plain answers, no hype. If something here conflicts with your situation, trust your own facts and read [DISCLAIMER.md](DISCLAIMER.md).

## The basics

**What is Brandevegen?**
A 30-day guide, run through an AI assistant, that helps you get a job or land a client. It covers positioning, cold email, LinkedIn posts, optional ads and closing replies. A script checks your drafts against fixed rules.

**Does it guarantee a job or a client?**
No. It gives you structure, real proof and steady outreach. Results depend on your work, your market, timing and budgets.

**What is the difference between Track A and Track B?**
Track A is for getting a job: your proof is projects, repos and case notes, and the goal is an interview or referral. Track B is for landing a client: your offer is a service plus a small free sample, and the goal is a reply, a sample, then a paid scope. You can run both (Dual).

**Which AI should I use?**
Any of them. It is built for Claude, ChatGPT, Gemini, coding agents and local models. The Claude build installs as a skill. Use whatever you already have.

**Do I need to code?**
No. Paste drafts into the chat, and ask the assistant to run the checker if it has a code tool. If you can open a terminal, you can run the linter yourself.

**Does it cost anything?**
The repo is free. You pay for whatever AI app or domain you choose to use.

## Proof and honesty

**I have no experience or case studies. Can it write some?**
No. It never invents metrics, clients, quotes or testimonials. Instead it helps you design a small free sample (`/slice`) so you can create real proof in 24 to 48 hours.

**What do the words gate, ledger, slice and snapshot mean?**
A gate is a checkpoint you pass by finishing the work, not by waiting. The Evidence Ledger is your list of true, sourced facts. A free slice is a small free sample of your work. A snapshot is a short block of saved progress you paste into a new chat. `COMMANDS.md` has the full list.

**What does `VERIFY` mean?**
A claim you have not confirmed with a source. Items tagged `VERIFY` cannot go into emails, posts or ads until you clear them with `/ledger`.

**Why will it not add urgency or discounts?**
Fake scarcity damages trust and can break platform rules. If a deadline or discount is real, you can state it yourself.

## Cold email

**Why 74 to 80 words?**
Short plain-text emails are easier to read in one breath and survive inbox summaries. The target is 74 to 80 words, with a hard ceiling under 90.

**Why no links or attachments in Email 1?**
Links and attachments raise spam risk on a new sender. You can send them after the person replies.

**Why start domain warmup on Day 1?**
A new sending domain needs 2 to 4 weeks of gradual use before mailbox providers trust it. If you wait until Week 4, your outreach starts cold. If you only send from a long-used mailbox in small volume, ask `/deliverability` whether you need a secondary domain at all.

**Why is "stop" not allowed in the opt-out line?**
Some filters treat it as a spam signal. The template uses "nope" instead.

**Is cold email legal?**
Rules differ by country and by whether you email a person or a company address (for example CAN-SPAM in the US, GDPR and ePrivacy in the EU, CASL in Canada). Brandevegen is not legal advice. Check the rules where you and your recipients live, honor opt-outs, and use accurate sender details.

## LinkedIn

**What is the 360Brew check?**
`/coherence` compares your headline, About section, role descriptions, skills and country with your niche keywords. LinkedIn's systems use profile signals to decide who sees your posts, so a mismatch can limit reach.

**Why no links in the post body?**
The rules say to put links in a first comment about 20 minutes later. This keeps the post readable and avoids reach penalties that creators commonly report. Platform behavior changes, so treat it as a working rule, not a law.

**What is the POV swap test?**
Replace your name with a peer's. If a sentence is still true, it says nothing about you, so rewrite it with your own detail.

## The linter

**It flagged a word I need. Can I keep it?**
Yes, if the word is accurate for your field, for example "solution" in a software context. The list exists to catch filler. Use the flag as a prompt to ask whether a plainer word works. For client-facing copy, prefer the plainer word.

**Why run a script instead of asking the AI to count?**
Language models miscount words and characters. The script is exact.

**The linter says PASS. Is my email good?**
PASS means it follows the format rules. It does not judge whether the offer is right for the person. Read it once as the recipient.

**The Python script does not run in my AI app. What now?**
Most chat apps (Gemini web, Perplexity, Grok) cannot run a script from your files, and some need a code tool switched on. Use the bundle for your host in `downloads/`. The two Gemini web bundles (a Skill and a Gem) contain no code at all, and every bundle works without Python through No-Code Mode, which counts carefully by hand and labels every count "manual count". For exact counts, run `python3 brandevegen_lint.py email draft.txt` on your own computer. It needs Python 3.6 or newer and no packages. On Windows try `python` or `py` if `python3` is not found.

**Which download should I use?**
Pick the zip named for your AI app in `downloads/`. Each contains a `README-INSTALL.md` with the steps. If your app is not listed, use `generic-chat`.

## Memory and privacy

**What does `/save` do?**
It prints a short Memory Snapshot (under 45 lines) with your track, gate, keywords, ledger and next step. Paste it with `/load` into any chat to resume.

**What should I not paste into the chat?**
Passwords, API keys, ID or card numbers, and private details about other people. Use first names and business facts only. Check the privacy terms of your AI provider.

## Repos and maintenance

**Why are there three repos?**
All three carry the latest version (v1.3c) on `main`. `Brandvegen` is the main repo people find first. `Brandvegen-Copy` is the working source the builds come from. `Brandvegen-Claudette` is the Claude-native build, generated from the source. Older versions (v1.3a, v1.3b) are kept as archive branches, listed in `docs/VERSIONS.md`.

**How are they kept in sync and backed up?**
Every change starts in the shadow edition, the Claude build is regenerated by script, and a `backup/` branch is created before each update. The maintenance policy is in the `Brandvegen-Copy` repo.

**How do I report a problem or suggest a change?**
Open an issue in the repo you use, and include the command you ran and the text the assistant returned.
