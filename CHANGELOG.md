# Changelog

What changed and when. Newest first.

## 0.8.1 (2026-12-26)

- More phrases open the right part. Added lookup rows for wording people commonly use that the tables did not have: limiting beliefs, "what's holding me back", perfectionism, procrastination, overthinking, fear of failure, self-doubt, not feeling qualified, and recession worries (`hormozi-founder`); a lead who ghosts, and a buyer who needs a boss's approval (`hormozi-sales`); "happy with who they use now" (`hormozi-leads`); word of mouth and late-paying clients (`hormozi-scale`). No new teaching: each row points at a section that already existed.
- 15 new routing test phrases.

## 0.8.0 (2026-12-26)

- New `docs/adding-material.md`: how to get video captions and course transcripts, and the read, sort, write steps for turning them into skills.
- README: the sources section is now a simple list of what was read (courses, lesson counts, YouTube date range) and what has not been read yet.
- Works in more AI tools. New `install.sh` links the skills into `~/.agents/skills` (read by Codex, Gemini CLI and GitHub Copilot) and `~/.claude/skills`. New `AGENTS.md` for tools that read it.
- One-file copies of each skill in `dist/` for chat apps such as Grok, Perplexity, ChatGPT and Gemini. Built by `scripts/build_bundles.py`.
- Update notices. A new `VERSION` file, a Claude Code plugin hook that shows a one-line note at session start when a newer version is out, and an "Updates" section in each skill for other tools. `scripts/update.sh` gets the newest version. The check reads a version number only, never updates without a yes, and can be turned off with `HORMOZI_MENTOR_NO_UPDATE_CHECK=1`.
- `scripts/check_routing.py` now also checks that the version numbers match, `dist/` is fresh, and the shared blocks are the same in every skill.

## 0.7.0 (2026-12-26)

- Proofread all 79 part files added in 0.5.0, end to end. Each one had at least one real fix. The main kinds: tactics that could mislead or pressure a buyer now teach an honest version; worked sums that left something out are corrected; legal, health, money and employment topics now say to check locally or see a professional; and sections now say what to do with no money, no customers, or a one-person business.
- Review requests now follow review-site rules: every customer is asked, no rewards for good ratings, no staff review quotas.
- The founder and mindset parts now check on the user first and point to a doctor, therapist, crisis line or emergency services when someone sounds unwell or unsafe.
- New "How to talk" section in every skill: the mentor coaches in the blunt, plain, numbers-first manner he teaches in. It is a style written fresh, never his sentences, and the mentor never claims to be him.
- New lookup rows and test phrases for the sections the proofread added.

## 0.6.0 (2026-12-26)

- Read the 23 course lessons that were only half read before. The full written transcript is on each lesson page, so every lesson in the Offers, Leads and Money Models courses is now read in full.
- Studied the free $100M Scaling Roadmap course for the first time (the overview and all ten stages).
- `hormozi-scale`: nine new parts on the scaling roadmap by team size: placing a business on the map, stages 0 to 2 (starting), and one part each for stages 3 to 9, so a question about one stage opens only that stage. `hormozi-mentor` now hands stage and team-size questions to it.
- `hormozi-scale`: `scale-leads` and `lead-getters` filled out from the full lessons: setting an Open to Goal target, knowing when a channel is used up, test rules, what a referral costs the customer, sizing a referral reward, when an agency fits, affiliate commissions and their limits.
- `hormozi-offers`: `offer-builder` and `offer-enhancers` filled out: the coverage check, where to spend costly delivery, partner bonuses, limits on bonuses, the guarantee sum, conditional guarantees, stacking two guarantees, all-sales-final, naming.
- `hormozi-leads`: `lead-magnets`, `outreach`, `content` and `paid-ads` filled out: finding where a magnet breaks, warm and cold outreach line by line, voicemail, benchmarks, why a post falls flat, where an ask goes, studying ads before writing, what to do when a test loses money, and whether the ads or the business model is the problem.
- `hormozi-money`: `upsells-downsells` and `continuity` filled out: building an add-on menu, payment plans and missed payments, trials with conditions, feature downsells, the continuity bonus, and discount structures.
- Reviewers then checked every new section for gaps and edge cases (no money, no customers, local versus online, regulated fields, outside the US) and fixed what they found.
- Where a lesson's wording could mislead a buyer, the skills teach an honest version and say why. New source disagreements are listed in `SOURCES.md`.
- `hormozi-scale`: agencies and affiliates moved out of `lead-getters` into their own parts, `agencies` and `affiliates`, to keep each part short.
- Five more long parts split so each opens faster, with no teaching changed: `cold-outreach` out of `outreach`, `ad-profit` out of `paid-ads`, `guarantees` out of `offer-enhancers`, `continuity-offers` out of `continuity`, and `upsells-downsells` into `upsells` and `downsells`.
- About 165 new lookup rows and 110 new test phrases.

## 0.5.0 (2026-12-26)

- Studied the rest of his YouTube channel (October 2023 to December 2026, 234 more videos). 526 of 535 videos read; the nine that could not be read are listed in `SOURCES.md`.
- `hormozi-mentor`: now has its own parts on diagnosis, the constraint loop, and priorities.
- `hormozi-offers`: new parts on customer fit, product improvement, service models, ways to win, risk reversal, and pricing tools.
- `hormozi-leads`: new parts on buyer-focused content, selling from content, personal brand, influence, content from customers, first-customer plays, reaching bigger audiences, outreach plays, the email list, webinar and video funnels, seasonal promotions, making ads, ad angles, and proof.
- `hormozi-sales`: new parts on the diagnostic sale, call set-up and openers, reframes and questions, discovery and voice, the pre-call video and quoting, webinar selling, work between calls, pipeline and follow-up, setting and qualifying, sales hiring and training, sales pay, and drills and the manager's day.
- `hormozi-money`: new parts on customer numbers, the front offer, affording growth, cash tactics, upsell timing, retention stages, cancellations and complaints, repeat buying, local regulars, and customer communities and events.
- `hormozi-scale`: new parts on reach and channels, one priority, referral plays, partner deals, audience partners, and events and booths.
- `hormozi-team`: new parts on AI and automation, picking people, recruiting budget and sources, leaders and standards, hard conversations, training and instructions, calendar and meetings, structure and projects, handing over, and vendors and weak points.
- `hormozi-founder`: new parts on opportunity filters, choosing a model, push or pivot, business value, lessons and pace, learning and practice, buying skills, hard seasons, toughness and trade-offs, self-talk tools, attacks and circles, and competitive advantage.
- Where his later teaching differs from his earlier teaching, both are kept with a note on when each fits. The list is in `SOURCES.md`.
- README and `SOURCES.md` now say plainly that the free course for each book was studied, and the printed books were not.
- Fixed `.claude-plugin/plugin.json`, which was empty in 0.4.0.

## 0.4.0 (2026-12-26)

- Studied the next 148 YouTube videos (November 2021 to October 2023). 292 videos read so far.
- `hormozi-sales`: new parts on the objection model, trust and taking payment, the sales-team system, and sales management.
- `hormozi-founder`: new parts on selling a business, focus tools, leverage and paths, deals and negotiation, mindset exercises, and personal money habits.
- `hormozi-leads`: new parts on brand, the content system, and writing.
- `hormozi-offers`: new parts on menus and anchors, and physical products.
- `hormozi-money`: new parts on retention habits and lifetime value.
- `hormozi-scale`: new parts on growth walls, and partners and launches.
- `hormozi-team`: new parts on pay and incentives, and culture and rewards.
- More test phrases, and more source disagreements written down in `SOURCES.md`.

## 0.3.0 (2026-12-26)

- Studied the 144 oldest videos on his YouTube channel (2018 to November 2021) and folded the lessons in.
- Three new skills: `hormozi-sales` (sales calls, objections, sales teams), `hormozi-team` (hiring, managing, operations, the owner stepping out, partners), `hormozi-founder` (decisions, picking a business, skills and mindset, the owner's own money).
- `hormozi-offers`: new parts on price changes, value and margin, delivery and product, capacity and demand.
- `hormozi-leads`: new parts on ad copy, landing pages, and lead quality.
- `hormozi-scale`: new parts on turning a goal into a weekly plan and on ways to scale a service business.
- `hormozi-money`: new parts on cash flow and keeping customers.
- `hormozi-mentor`: now routes to all seven specialist skills and places the user by stage.
- `SOURCES.md` lists every video read.

## 0.2.0 (2026-12-26)

- Added a license (MIT).
- Added plugin files so the skills install with one command.
- Added `CLAUDE.md` with the rules for building this repo.
- Added `SOURCES.md`, a log of what has been read and what is still missing.
- Added `tests/routing-phrases.md` and `scripts/check_routing.py` to check that phrases land on the right section.

## 0.1.1 (2026-12-25)

- Folded 14 skills into 5: `hormozi-mentor`, `hormozi-offers`, `hormozi-leads`, `hormozi-scale`, `hormozi-money`.
- Each specialist skill now has a lookup table that matches what the user says to one part and one section.
- Teaching moved into `parts/` files that are opened one at a time.

## 0.1.0 (2026-12-25)

- First 14 skills, built from the free official $100M Offers, $100M Leads, and $100M Money Models courses.
- README with the unofficial note, skill list, and sources.
