# Routing test phrases

Things a real person might say, and where each one should land. Use this to check the phrase matching works.

## How to test

1. Run `python3 scripts/check_routing.py`. It confirms every row below points at a skill, part, and section that exist.
2. For a live test, start a fresh chat with the skills installed, paste one phrase, and see which skill opens and which part it reads. If it lands somewhere else, fix the lookup table or the skill's description, then add the phrase here.

These phrases are worded differently from the lookup tables on purpose. A phrase copied from the table proves nothing.

A `-` in the Part column means the skill's own `SKILL.md` should handle it.

| # | The user says | Skill | Part | Section |
|---|---|---|---|---|
| 1 | I don't even know what's wrong with my business | `hormozi-mentor` | - | - |
| 2 | Where should I focus this month? | `hormozi-mentor` | - | - |
| 3 | I've got a great service but the phone never rings | `hormozi-mentor` | - | - |
| 4 | Is selling to restaurant owners a good idea? | `hormozi-offers` | `parts/market-and-pricing.md` | Score the market on four things |
| 5 | I help everyone, is that a problem? | `hormozi-offers` | `parts/market-and-pricing.md` | Niche down |
| 6 | I charge $50 a month and I'm exhausted | `hormozi-offers` | `parts/market-and-pricing.md` | Part 2: Set the price |
| 7 | Everyone else in my town is cheaper than me | `hormozi-offers` | `parts/market-and-pricing.md` | The trap to avoid |
| 8 | Here's my sales page, tear it apart | `hormozi-offers` | `parts/offer-builder.md` | Audit mode |
| 9 | People say it sounds nice and then disappear | `hormozi-offers` | `parts/offer-builder.md` | The Value Equation |
| 10 | I want to put together a package from scratch | `hormozi-offers` | `parts/offer-builder.md` | Build mode |
| 11 | My package has 20 things in it and it's killing me to deliver | `hormozi-offers` | `parts/offer-builder.md` | Step 5: Trim and stack |
| 12 | What extras can I throw in to sweeten the deal? | `hormozi-offers` | `parts/offer-enhancers.md` | 1. Bonuses |
| 13 | Customers are scared they'll waste their money | `hormozi-offers` | `parts/offer-enhancers.md` | 2. Guarantees |
| 14 | Can I just say there are only 3 spots left? | `hormozi-offers` | `parts/offer-enhancers.md` | 3. Scarcity and urgency |
| 15 | I need a catchy title for my 6-week program | `hormozi-offers` | `parts/offer-enhancers.md` | 4. Naming |
| 16 | I have 2,000 followers, are those leads? | `hormozi-leads` | `parts/lead-magnets.md` | First, what counts as a lead |
| 17 | What freebie would get people to give me their email? | `hormozi-leads` | `parts/lead-magnets.md` | Build one in seven steps |
| 18 | I just started and I have zero clients | `hormozi-leads` | `parts/outreach.md` | Part 1: Warm outreach |
| 19 | I feel weird messaging people I know | `hormozi-leads` | `parts/outreach.md` | Invite without pitching |
| 20 | Should I do my first few jobs for nothing? | `hormozi-leads` | `parts/outreach.md` | The first five are free |
| 21 | Write a short email to a stranger who owns a gym | `hormozi-leads` | `parts/outreach.md` | Part 2: Cold outreach |
| 22 | I sent 20 DMs and got nothing back | `hormozi-leads` | `parts/outreach.md` | 3. Get volume |
| 23 | I never know what to make videos about | `hormozi-leads` | `parts/content.md` | Five places topics come from |
| 24 | People scroll past my posts in two seconds | `hormozi-leads` | `parts/content.md` | Part 1: Grow the audience |
| 25 | Am I selling too much on Instagram? | `hormozi-leads` | `parts/content.md` | Giving and asking |
| 26 | Is it time to try Facebook ads? | `hormozi-leads` | `parts/paid-ads.md` | Step 1: Pick one platform |
| 27 | Write me a Facebook ad for my cleaning business | `hormozi-leads` | `parts/paid-ads.md` | Step 3: Write the ad |
| 28 | I spent $2,000 on ads and made $800 | `hormozi-leads` | `parts/paid-ads.md` | Part 2: Make it pay |
| 29 | Growth has been flat for six months | `hormozi-scale` | `parts/scale-leads.md` | Stage 2: Better |
| 30 | How many calls a day is enough? | `hormozi-scale` | `parts/scale-leads.md` | The Rule of 100 |
| 31 | Should I start a TikTok on top of my YouTube? | `hormozi-scale` | `parts/scale-leads.md` | Stage 3: New |
| 32 | I tried flyers once and they don't work | `hormozi-scale` | `parts/scale-leads.md` | Check the sample size before quitting |
| 33 | My customers love me but never tell their friends | `hormozi-scale` | `parts/lead-getters.md` | Part 1: Customers (referrals) |
| 34 | What should I give people for sending me business? | `hormozi-scale` | `parts/lead-getters.md` | Seven ways to ask |
| 35 | I need to get sales off my plate | `hormozi-scale` | `parts/lead-getters.md` | Part 2: Employees |
| 36 | I'm paying a marketing firm $5k a month and seeing nothing | `hormozi-scale` | `parts/lead-getters.md` | Part 3: Agencies |
| 37 | Can I pay other businesses to recommend me? | `hormozi-scale` | `parts/lead-getters.md` | Part 4: Affiliates |
| 38 | How much does it cost me to land one client? | `hormozi-money` | `parts/money-model.md` | Cost to get a customer |
| 39 | We're selling more than ever and the bank account is empty | `hormozi-money` | `parts/money-model.md` | Payback period |
| 40 | Is a customer worth more than I pay to get them? | `hormozi-money` | `parts/money-model.md` | The 3-to-1 rule |
| 41 | What do I sell first, second, and third? | `hormozi-money` | `parts/money-model.md` | Part 3: Build the model |
| 42 | Is 15% off enough to get people in? | `hormozi-money` | `parts/attraction-offers.md` | Free, discount, or full price |
| 43 | I want to raffle off a free year of service | `hormozi-money` | `parts/attraction-offers.md` | 2. Free giveaway |
| 44 | Should I run a free webinar before pitching my $5k program? | `hormozi-money` | `parts/attraction-offers.md` | 6. Free with consumption |
| 45 | What else can I sell someone who just bought? | `hormozi-money` | `parts/upsells-downsells.md` | Part 1: Upsells |
| 46 | Everyone tries to talk my price down | `hormozi-money` | `parts/upsells-downsells.md` | 3. Anchor upsell |
| 47 | How do I get past clients to come back? | `hormozi-money` | `parts/upsells-downsells.md` | 4. Rollover upsell |
| 48 | She said she can't afford it, do I drop the price? | `hormozi-money` | `parts/upsells-downsells.md` | Part 2: Downsells (after a no) |
| 49 | Can they pay half now and half later? | `hormozi-money` | `parts/upsells-downsells.md` | 1. Payment plans |
| 50 | I want income that comes in every month | `hormozi-money` | `parts/continuity.md` | Structures |
| 51 | A tenth of my members quit every month | `hormozi-money` | `parts/continuity.md` | The math |
| 52 | How do I get people onto a yearly plan? | `hormozi-money` | `parts/continuity.md` | 2. Continuity discount |
| 53 | Should there be a sign-up fee? | `hormozi-money` | `parts/continuity.md` | 3. Waived fee |

## Tricky ones (two skills could claim it)

When a phrase fits two skills, the order is offers, leads, money, scale.

| # | The user says | Should land on | Why |
|---|---|---|---|
| A | My ads get clicks but nobody buys | `hormozi-offers` first | Clicks with no sales usually means the offer, not the ad |
| B | Should I discount to get more customers? | `hormozi-money` (attraction offers) | A front-end discount is an attraction offer question. Discounting the core price is `hormozi-offers` |
| C | Should I offer a free trial? | `hormozi-money` | Trials live with front-end offers and downsells |
| D | Customers keep cancelling | `hormozi-scale` (referrals) first | Fix the product before the cancellation terms in `hormozi-money` |
| E | Should I offer a guarantee on my subscription? | `hormozi-offers` | Guarantees live in offers, whatever the product |
