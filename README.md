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

Two kinds of official, public material so far:

**The free courses**, published by Acquisition.com (one for each book, plus the scaling roadmap):

- [$100M Offers course](https://www.acquisition.com/training/offers)
- [$100M Leads course](https://www.acquisition.com/training/leads)
- [$100M Money Models course](https://www.acquisition.com/training/money/context)
- [$100M Scaling Roadmap course](https://www.acquisition.com/training/scalingstart)

Every lesson in these four courses has been read in full, from the written transcript on the lesson page.

**His YouTube channel**: every video on the Videos tab up to 2026-12-20 that has captions (526 of 535). See `SOURCES.md` for the video-by-video list.

A note on the books: the three free courses above teach the same frameworks as the books *$100M Offers*, *$100M Leads*, and *$100M Money Models*, lesson by lesson, and those courses were the first thing studied. The printed books themselves have not been read, because there is no legal free copy. They can be added from copies the repo owner has bought.

Not covered yet: the printed books and audiobooks, YouTube Shorts and live streams, podcast episodes, the Sales Teams course (video only, with no written transcript), and the Lost Chapters book.

## Please read

- This is business education, not legal, tax, or financial advice.
- Results Alex Hormozi describes from his own companies are his history. They are not typical and not a promise.
- Offers with guarantees, free trials, subscriptions, giveaways, referral rewards, and outreach have legal rules that differ by place. Check with a lawyer before you launch them.
- The skills tell the AI to keep scarcity, deadlines, and prices honest. Please keep it that way.
