# Alex Hormozi Mentor

Regularly updated Alex Hormozi skills that mentor you in building a business. Based on his YouTube videos, books, websites, and podcasts.

> **Unofficial.** This project is not affiliated with, endorsed by, or sponsored by Alex Hormozi or Acquisition.com.

## What this is

A set of skills for Claude (and other AI agents that read `SKILL.md` files). Each skill teaches the AI one part of how Alex Hormozi approaches business, so it can coach you through your own.

The skills are written in original words. They apply his frameworks to your situation. They do not copy his books or courses. To learn from the source, go to his free courses at [acquisition.com/training](https://www.acquisition.com/training) or buy the books.

## The skills

There are five. Start with `hormozi-mentor` if you aren't sure what your problem is.

| Skill | Ask it things like | Covers |
|---|---|---|
| `hormozi-mentor` | "Mentor me." "Why isn't my business growing?" "Where do I start?" | Finds your biggest constraint and sends you to the right skill |
| `hormozi-offers` | "Why won't people buy?" "How much should I charge?" "Should I offer a guarantee?" "Name my offer." | Market and niche, pricing, the Value Equation, building an offer, bonuses, guarantees, scarcity, urgency, naming |
| `hormozi-leads` | "How do I get my first customers?" "What should I post?" "Write me a cold email." "My ads aren't working." | Lead magnets, warm and cold outreach, free content, paid ads |
| `hormozi-scale` | "I've hit a plateau." "How do I get more referrals?" "Should I hire?" "Should I use an agency?" | More Better New, the Rule of 100, referrals, employees, agencies, affiliates |
| `hormozi-money` | "I'm always short on cash." "What should I upsell?" "They said it's too expensive." "How do I get recurring revenue?" | Customer math, money models, attraction offers, upsells, downsells, subscriptions |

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

**As a plugin (easiest).** In Claude Code, run:

```
/plugin install hormozi-mentor --marketplace austinboth5/Alex-Hormozi-Mentor
```

On older versions of Claude Code, do it in two steps:

```
/plugin marketplace add austinboth5/Alex-Hormozi-Mentor
/plugin install hormozi-mentor@alex-hormozi-mentor
```

**By hand.** Copy the skill folders into your Claude skills folder:

```bash
git clone https://github.com/austinboth5/Alex-Hormozi-Mentor.git
cp -r Alex-Hormozi-Mentor/skills/* ~/.claude/skills/
```

Then ask Claude something like "mentor me on my business" or "audit my offer."

## Other files in this repo

| File | What it is |
|---|---|
| `SOURCES.md` | Everything that has been read to build the skills, and what is still missing |
| `CHANGELOG.md` | What changed and when |
| `CLAUDE.md` | The rules for adding to this repo |
| `tests/routing-phrases.md` | Test phrases and where each should land |
| `scripts/check_routing.py` | Checks the lookup tables point at real sections |
| `LICENSE` | MIT. Use, change, and share it; keep the notice |

## Where the material comes from

So far, the free official courses that go with each book, published by Acquisition.com:

- [$100M Offers course](https://www.acquisition.com/training/offers)
- [$100M Leads course](https://www.acquisition.com/training/leads)
- [$100M Money Models course](https://www.acquisition.com/training/money/context)

Not covered yet: the books themselves, his YouTube videos, podcast episodes, the Sales Teams and Scaling Roadmap courses, and the Lost Chapters book. See `SOURCES.md` for the lesson-by-lesson list.

## Please read

- This is business education, not legal, tax, or financial advice.
- Results Alex Hormozi describes from his own companies are his history. They are not typical and not a promise.
- Offers with guarantees, free trials, subscriptions, giveaways, referral rewards, and outreach have legal rules that differ by place. Check with a lawyer before you launch them.
- The skills tell the AI to keep scarcity, deadlines, and prices honest. Please keep it that way.
