# Alex Hormozi Mentor

Regularly updated Alex Hormozi skills that mentor you in building a business. Based on the free courses he publishes (one for each of his books, plus his scaling roadmap) and on his YouTube channel.

> **Unofficial.** This project is not affiliated with, endorsed by, or sponsored by Alex Hormozi or Acquisition.com.

## What this is

A set of skills for Claude (and other AI agents that read `SKILL.md` files). Each skill teaches the AI one part of how Alex Hormozi approaches business, so it can coach you through your own.

The mentor talks in the blunt, plain, numbers-first manner he teaches in, but it is not him and does not pretend to be. The skills are written in original words. They apply his frameworks to your situation. They do not copy his books or courses. To learn from the source, go to his free courses at [acquisition.com/training](https://www.acquisition.com/training) or buy the books.

## The skills

There are eight. Start with `hormozi-mentor` if you aren't sure what your problem is.

| Skill | Ask it things like | Covers |
|---|---|---|
| `hormozi-mentor` | "Mentor me." "Why isn't my business growing?" "Where do I start?" | Finds your biggest constraint, places you by stage, sorts what to fix first, and sends you to the right skill |
| `hormozi-offers` | "Why won't people buy?" "How much should I charge?" "How do I raise my prices?" "Name my offer." | Market and niche, pricing and price rises, the Value Equation, building an offer, delivery, menus and anchors, physical products, customer fit, service models, ways to stand out, bonuses, guarantees and risk reversal, scarcity, urgency, naming |
| `hormozi-leads` | "How do I get my first customers?" "What should I post?" "Write me a cold email." "My ads aren't working." | Lead magnets, warm and cold outreach, free content and the content system, writing, brand, paid ads, making ads, ad copy, landing pages, lead quality, proof, the email list, webinar and video funnels, seasonal promotions |
| `hormozi-sales` | "How do I run a sales call?" "They said it's too expensive." "They need to ask their spouse." "My reps can't close." | Running a sales conversation, objections and closing language, trust and taking payment, the diagnostic sale, webinar selling, follow-up, building, paying and managing a sales team |
| `hormozi-money` | "I'm always short on cash." "What should I upsell?" "Customers keep cancelling." "How do I get recurring revenue?" | Customer math, cash flow, attraction offers, upsells, downsells, subscriptions, lifetime value, keeping customers, cancellations and complaints, repeat buying, customer communities |
| `hormozi-scale` | "I've hit a plateau." "How do I get more referrals?" "What should I do each week to hit my goal?" "Should I franchise?" "What stage is my business at?" | More Better New, the Rule of 100, goal-to-plan math, the ten-stage scaling roadmap by team size, growth walls, referrals, employees, agencies, affiliates, partners and launches, events, one priority at a time, ways to scale a service business |
| `hormozi-team` | "Who should I hire first?" "Should I give this person a raise?" "Nothing gets done unless I do it." "Should I take a partner?" | Hiring and pay, incentives, managing people, culture, operations and capacity, AI and automation, hard conversations, the owner's calendar, the owner stepping out, partners and equity |
| `hormozi-founder` | "Should I quit my job?" "Which business should I start?" "I can't decide." "I keep chasing new ideas." | Decisions and focus, picking a business, leverage, deals, selling a business, what a business is worth, competitive advantage, skills and mindset, hard seasons, the owner's own money |

### How a skill finds the right answer

Each skill is a small folder:

```
hormozi-offers/
  SKILL.md              <- the lookup table
  parts/
    market-and-pricing.md
    offer-builder.md
    offer-enhancers.md
```

`SKILL.md` holds a table that matches what you said to one part and one section. The AI opens only that part, so a question about guarantees doesn't drag in everything about pricing. Think of it like a book's index: you look up the phrase and turn to that page.

## Install

These are plain "Agent Skills" (folders with a `SKILL.md`), so they work in more than one AI tool.

### Claude Code (plugin, easiest)

```
/plugin marketplace add austinboth5/Alex-Hormozi-Mentor
/plugin install hormozi-mentor@alex-hormozi-mentor
```

### Codex, Gemini CLI, GitHub Copilot, and other tools that read Agent Skills

One command (Mac, Linux, or Windows with Git Bash or WSL):

```bash
curl -fsSL https://raw.githubusercontent.com/austinboth5/Alex-Hormozi-Mentor/main/install.sh | sh
```

Or, if you would rather read the script before running it:

```bash
git clone https://github.com/austinboth5/Alex-Hormozi-Mentor.git ~/.hormozi-mentor
sh ~/.hormozi-mentor/install.sh
```

The installer keeps one copy in `~/.hormozi-mentor` and links the eight skills into `~/.agents/skills`, the shared skills folder those tools read. If you have Claude Code it links them into `~/.claude/skills` too (skip this if you already use the plugin, or you will see each skill twice). It never overwrites a folder that is already there. To remove the links: `sh ~/.hormozi-mentor/install.sh --uninstall`.

If your tool uses a different skills folder, copy or link the folders inside `~/.hormozi-mentor/skills/` into it.

### Chat apps: Grok, Perplexity, ChatGPT, Gemini

Chat apps cannot install folders, so `dist/` has each skill as one file. Download `dist/hormozi-mentor.md` plus the specialist files you want, and add them as files to a Grok project, a Perplexity Space, a ChatGPT project, or a Gemini Gem. Then say "use the Hormozi Mentor file to mentor me on my business". The files are long, so add only the ones you need.

Then ask something like "mentor me on my business" or "audit my offer."

## Updates

- **Claude Code plugin.** When a session starts, the plugin reads one small file from this repo (`VERSION`) and shows a one-line note if a newer version is out. To update, run `/plugin marketplace update alex-hormozi-mentor`. To get updates by themselves, open `/plugin`, go to Marketplaces, and turn on auto-update for this one.
- **Installed with `install.sh`.** The skills ask your AI to run the same check once per conversation and pass on the note. To update, say yes, or run `sh ~/.hormozi-mentor/scripts/update.sh`. One update covers every tool that was linked.
- **Chat apps.** The file tells the AI to compare its version with this repo if it can browse the web. To update, download the new file from `dist/` and replace the old one.

The check only reads a version number. It sends nothing about you, changes nothing, runs at most once a day, and never updates without your yes. Turn it off with `export HORMOZI_MENTOR_NO_UPDATE_CHECK=1`.

## Other files in this repo

| File | What it is |
|---|---|
| `SOURCES.md` | Everything that has been read to build the skills, and what is still missing |
| `CHANGELOG.md` | What changed and when |
| `CLAUDE.md` | The rules for adding to this repo |
| `docs/adding-material.md` | How the courses and videos were studied, so anyone can carry on |
| `tests/routing-phrases.md` | Test phrases and where each should land |
| `scripts/check_routing.py` | Checks the lookup tables point at real sections |
| `AGENTS.md` | Short notes for AI tools that open this folder |
| `install.sh` | Installs the skills for Codex, Gemini CLI, Copilot and Claude Code |
| `scripts/check_update.sh`, `scripts/update.sh` | Tell you when a newer version is out, and get it |
| `dist/` | Each skill as one file, for chat apps |
| `VERSION` | The current version number |
| `LICENSE` | MIT. Use, change, and share it; keep the notice |

## What it has learned from

Only official, public Alex Hormozi material. Here is the full list.

**Read in full**

| What | How much | Covers up to |
|---|---|---|
| [$100M Offers course](https://www.acquisition.com/training/offers) | All 9 lessons | Read 2026-12-26 |
| [$100M Leads course](https://www.acquisition.com/training/leads) | All 16 lessons | Read 2026-12-26 |
| [$100M Money Models course](https://www.acquisition.com/training/money/context) | All 31 lessons | Read 2026-12-26 |
| [$100M Scaling Roadmap course](https://www.acquisition.com/training/scalingstart) | All 11 lessons | Read 2026-12-26 |
| [His YouTube channel](https://www.youtube.com/@AlexHormozi/videos) (long videos) | 526 of 535 videos | Videos posted 2018-07-20 to 2026-12-20 |

The four courses are free trainings from Acquisition.com. Each lesson was read from the written transcript on its page. The nine YouTube videos that were skipped had no captions or would not load.

**Not read yet**

- The printed books: *$100M Offers*, *$100M Leads*, *$100M Money Models*, and *$100M Lost Chapters*
- The audiobooks
- YouTube videos posted after 2026-12-20
- YouTube Shorts and live streams
- The Game podcast
- The $100M Sales Teams course (video only, with no written transcript)
- Worksheets and PDF downloads linked from the lessons

A note on the books: the Offers, Leads, and Money Models courses teach the same frameworks as the books of the same names, lesson by lesson. So the ideas in those books are covered, but the printed books themselves have not been read, because there is no legal free copy. They can be added from copies the repo owner has bought.

See `SOURCES.md` for the lesson-by-lesson and video-by-video list.

## Please read

- This is business education, not legal, tax, or financial advice.
- Results Alex Hormozi describes from his own companies are his history. They are not typical and not a promise.
- Offers with guarantees, free trials, subscriptions, giveaways, referral rewards, and outreach have legal rules that differ by place. Check with a lawyer before you launch them.
- The skills tell the AI to keep scarcity, deadlines, and prices honest. Please keep it that way.
