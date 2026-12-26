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
| 13 | Customers are scared they'll waste their money | `hormozi-offers` | `parts/guarantees.md` | 2. Guarantees |
| 14 | Can I just say there are only 3 spots left? | `hormozi-offers` | `parts/offer-enhancers.md` | 3. Scarcity and urgency |
| 15 | I need a catchy title for my 6-week program | `hormozi-offers` | `parts/offer-enhancers.md` | 4. Naming |
| 16 | I have 2,000 followers, are those leads? | `hormozi-leads` | `parts/lead-magnets.md` | First, what counts as a lead |
| 17 | What freebie would get people to give me their email? | `hormozi-leads` | `parts/lead-magnets.md` | Build one in seven steps |
| 18 | I just started and I have zero clients | `hormozi-leads` | `parts/outreach.md` | Part 1: Warm outreach |
| 19 | I feel weird messaging people I know | `hormozi-leads` | `parts/outreach.md` | Invite without pitching |
| 20 | Should I do my first few jobs for nothing? | `hormozi-leads` | `parts/outreach.md` | The first five are free |
| 21 | Write a short email to a stranger who owns a gym | `hormozi-leads` | `parts/cold-outreach.md` | Part 2: Cold outreach |
| 22 | I sent 20 DMs and got nothing back | `hormozi-leads` | `parts/cold-outreach.md` | 3. Get volume |
| 23 | I never know what to make videos about | `hormozi-leads` | `parts/content.md` | Five places topics come from |
| 24 | People scroll past my posts in two seconds | `hormozi-leads` | `parts/content.md` | Part 1: Grow the audience |
| 25 | Am I selling too much on Instagram? | `hormozi-leads` | `parts/content.md` | Giving and asking |
| 26 | Is it time to try Facebook ads? | `hormozi-leads` | `parts/paid-ads.md` | Step 1: Pick one platform |
| 27 | Write me a Facebook ad for my cleaning business | `hormozi-leads` | `parts/paid-ads.md` | Step 3: Write the ad |
| 28 | I spent $2,000 on ads and made $800 | `hormozi-leads` | `parts/ad-profit.md` | Part 2: Make it pay |
| 29 | Growth has been flat for six months | `hormozi-scale` | `parts/scale-leads.md` | Stage 2: Better |
| 30 | How many calls a day is enough? | `hormozi-scale` | `parts/scale-leads.md` | The Rule of 100 |
| 31 | Should I start a TikTok on top of my YouTube? | `hormozi-scale` | `parts/scale-leads.md` | Stage 3: New |
| 32 | I tried flyers once and they don't work | `hormozi-scale` | `parts/scale-leads.md` | Check the sample size before quitting |
| 33 | My customers love me but never tell their friends | `hormozi-scale` | `parts/lead-getters.md` | Part 1: Customers (referrals) |
| 34 | What should I give people for sending me business? | `hormozi-scale` | `parts/lead-getters.md` | Seven ways to ask |
| 35 | I need to get sales off my plate | `hormozi-scale` | `parts/lead-getters.md` | Part 2: Employees |
| 36 | I'm paying a marketing firm $5k a month and seeing nothing | `hormozi-scale` | `parts/agencies.md` | Part 3: Agencies |
| 37 | Can I pay other businesses to recommend me? | `hormozi-scale` | `parts/affiliates.md` | Part 4: Affiliates |
| 38 | How much does it cost me to land one client? | `hormozi-money` | `parts/money-model.md` | Cost to get a customer |
| 39 | We're selling more than ever and the bank account is empty | `hormozi-money` | `parts/money-model.md` | Payback period |
| 40 | Is a customer worth more than I pay to get them? | `hormozi-money` | `parts/money-model.md` | The 3-to-1 rule |
| 41 | What do I sell first, second, and third? | `hormozi-money` | `parts/money-model.md` | Part 3: Build the model |
| 42 | Is 15% off enough to get people in? | `hormozi-money` | `parts/attraction-offers.md` | Free, discount, or full price |
| 43 | I want to raffle off a free year of service | `hormozi-money` | `parts/attraction-offers.md` | 2. Free giveaway |
| 44 | Should I run a free webinar before pitching my $5k program? | `hormozi-money` | `parts/attraction-offers.md` | 6. Free with consumption |
| 45 | What else can I sell someone who just bought? | `hormozi-money` | `parts/upsells.md` | Part 1: Upsells |
| 46 | Everyone tries to talk my price down | `hormozi-money` | `parts/upsells.md` | 3. Anchor upsell |
| 47 | How do I get past clients to come back? | `hormozi-money` | `parts/upsells.md` | 4. Rollover upsell |
| 48 | She said she can't afford it, do I drop the price? | `hormozi-money` | `parts/downsells.md` | Part 2: Downsells (after a no) |
| 49 | Can they pay half now and half later? | `hormozi-money` | `parts/downsells.md` | 1. Payment plans |
| 50 | I want income that comes in every month | `hormozi-money` | `parts/continuity.md` | Structures |
| 51 | A tenth of my members quit every month | `hormozi-money` | `parts/continuity.md` | The math |
| 52 | How do I get people onto a yearly plan? | `hormozi-money` | `parts/continuity-offers.md` | 2. Continuity discount |
| 53 | Should there be a sign-up fee? | `hormozi-money` | `parts/continuity-offers.md` | 3. Waived fee |
| 54 | I'm doing about $40k a month and have no idea what to work on next | `hormozi-mentor` | - | - |
| 55 | We set the same growth target three quarters running and never hit it | `hormozi-mentor` | - | - |
| 56 | I can't tell if my problem is not enough leads or bad closing | `hormozi-mentor` | - | - |
| 57 | My current company has stalled so I'm thinking of launching something new | `hormozi-mentor` | - | - |
| 58 | Prospects keep telling me they need to talk to their spouse first | `hormozi-sales` | - | - |
| 59 | I close fine myself but the two reps I hired can't | `hormozi-sales` | - | - |
| 60 | Nothing gets done unless I do it myself, and I need to hire a manager | `hormozi-team` | - | - |
| 61 | I hate my job and want to go full time on my side business | `hormozi-founder` | - | - |
| 62 | Nobody clicks my ad, what should the words on the picture be? | `hormozi-leads` | `parts/ad-copy.md` | Headline formula: duration + result + power word |
| 63 | I crammed ten benefits into my ad and it still flops | `hormozi-leads` | `parts/ad-copy.md` | One big idea |
| 64 | Every competitor promises the same thing, how do I use my client numbers to stand out? | `hormozi-leads` | `parts/ad-copy.md` | Turn customer results into hooks |
| 65 | My program is hard work, do I say that in the ad? | `hormozi-leads` | `parts/ad-copy.md` | Admit the downside first |
| 66 | Only 2 out of 100 visitors opt in on my page, where do I start? | `hormozi-leads` | `parts/landing-pages.md` | The top of the page decides |
| 67 | How many page experiments should I run at a time? | `hormozi-leads` | `parts/landing-pages.md` | One test a week |
| 68 | The people booking calls are broke, how do I screen them out? | `hormozi-leads` | `parts/lead-quality.md` | The five dials |
| 69 | I met a big name at a conference, how do I stay in touch without being annoying? | `hormozi-leads` | `parts/outreach.md` | Building relationships with people ahead of you |
| 70 | I want to do $500k next year but I have no idea what that means I should do each week | `hormozi-scale` | `parts/goal-to-plan.md` | Goal to calendar: the reverse chain |
| 71 | We sign new clients every month but the total never seems to go up | `hormozi-scale` | `parts/goal-to-plan.md` | The growth ceiling |
| 72 | My studio is at 180 members and I want 400, how many trials is that | `hormozi-scale` | `parts/goal-to-plan.md` | Inflow planning: holding a customer count |
| 73 | My salon is doing great, should I open another one or sell franchises | `hormozi-scale` | `parts/scale-service.md` | The decision rule |
| 74 | Can I just license my system to other owners instead of franchising | `hormozi-scale` | `parts/scale-service.md` | The franchise and license line |
| 75 | Things are going fine but I'm thinking of launching a second company on the side | `hormozi-scale` | `parts/scale-leads.md` | Before adding anything new |
| 76 | My ads were more efficient when I spent less, should I go back down | `hormozi-scale` | `parts/scale-leads.md` | Judge by dollars kept, not by ratios |
| 77 | Our clients love us but nobody ever sends their friends | `hormozi-scale` | `parts/lead-getters.md` | Why word of mouth is the one channel that compounds |
| 78 | I'm a one-person shop drowning in admin, is it time to bring someone on and for what? | `hormozi-team` | `parts/hiring-and-pay.md` | Who to hire first |
| 79 | My top closer is asking for a pay bump, how do I decide? | `hormozi-team` | `parts/hiring-and-pay.md` | What a person is worth |
| 80 | I told my assistant three times and it still isn't getting done | `hormozi-team` | `parts/managing-people.md` | Diagnose an under-performer |
| 81 | Support closes tickets fast but customers are unhappy, what should I measure? | `hormozi-team` | `parts/managing-people.md` | Paired metrics for each role |
| 82 | My coach says she's slammed but I can't see where her hours go | `hormozi-team` | `parts/operations.md` | Time study and utilization |
| 83 | A client moaned about our billing software, should we swap it out? | `hormozi-team` | `parts/operations.md` | The proportion test for complaints |
| 84 | If I took two months off the whole thing would collapse | `hormozi-team` | `parts/owner-role.md` | Does it run without you |
| 85 | A marketing guy will work for 20% of my company, good deal? | `hormozi-team` | `parts/partners-and-equity.md` | Pay for results instead of equity |
| 86 | On calls I end up explaining everything I know and then they vanish | `hormozi-sales` | `parts/sales-call.md` | Step 3: Say only three kinds of things |
| 87 | Walk me through the stages of a good sales conversation | `hormozi-sales` | `parts/sales-call.md` | Step 4: Run the CLOSER structure |
| 88 | Clients hit decent results but feel let down by what we promised | `hormozi-sales` | `parts/sales-call.md` | Set honest expectations |
| 89 | The buyer wants to go home and mull it over | `hormozi-sales` | `parts/objections-and-closes.md` | 2. Stall |
| 90 | A prospect told me another company does this for half my price | `hormozi-sales` | `parts/objections-and-closes.md` | Cheaper competitor |
| 91 | How should I phrase the question when I ask them to sign up? | `hormozi-sales` | `parts/objections-and-closes.md` | How to word the closing question |
| 92 | My new salesperson follows the script perfectly and nobody buys from her | `hormozi-sales` | `parts/sales-team.md` | Closing rate = skill x conviction |
| 93 | What should I measure to know if a salesperson is doing well? | `hormozi-sales` | `parts/sales-team.md` | Numbers for each rep |
| 94 | A friend wants me to do a 50/50 project on the side while I run my agency | `hormozi-founder` | `parts/decisions-and-focus.md` | The side-opportunity test |
| 95 | I lost money on a call I thought was smart, should I change how I decide things | `hormozi-founder` | `parts/decisions-and-focus.md` | Judge the decision, not the outcome |
| 96 | I run a gym, a meal prep company and a clothing brand and none of them are growing | `hormozi-founder` | `parts/decisions-and-focus.md` | One business at a time |
| 97 | I want to leave my 9 to 5 and go all in on my own thing | `hormozi-founder` | `parts/picking-a-business.md` | Should I quit my job |
| 98 | Two years into real estate and barely earning, thinking of trying e-commerce instead | `hormozi-founder` | `parts/picking-a-business.md` | The viability test before switching |
| 99 | My revenue has been flat for two years and I can't figure out what's wrong with me | `hormozi-founder` | `parts/skills-and-mindset.md` | Diagnose the owner |
| 100 | An old staff member opened the same business across town and is messaging my customers | `hormozi-founder` | `parts/people-and-critics.md` | Copycats and competitors |
| 101 | We are profitable but I put it all back in every month and take nothing home | `hormozi-founder` | `parts/owner-money.md` | Take money out on a schedule |
| 102 | I've got three weeks of cash left and rent is due, what do I do first? | `hormozi-money` | `parts/cash-flow.md` | Triage order |
| 103 | My clients pay me 60 days after I finish the job, can I change that? | `hormozi-money` | `parts/cash-flow.md` | Payment terms ladder |
| 104 | We sign 15 new members a month but the total never goes up | `hormozi-money` | `parts/retention.md` | The growth ceiling |
| 105 | What keeps people from cancelling a membership? | `hormozi-money` | `parts/retention.md` | Stickiness checklist |
| 106 | New clients go quiet right after they pay and drop out in month one | `hormozi-money` | `parts/retention.md` | Onboarding |
| 107 | Can my customers pay for my ads so I don't need funding? | `hormozi-money` | `parts/money-model.md` | Client-financed acquisition |
| 108 | My trainer costs me a third of what clients pay, is that ok? | `hormozi-money` | `parts/money-model.md` | Margin for a service business |
| 109 | They said it's too much, can I knock some off if they leave a review? | `hormozi-money` | `parts/downsells.md` | 4. Step-down ladder |
| 110 | We tripled what we charge next quarter, how many clients can I afford to lose? | `hormozi-offers` | `parts/price-changes.md` | The break-even check |
| 111 | I need to email my members that their rate is going up, help me word it | `hormozi-offers` | `parts/price-changes.md` | The price increase letter |
| 112 | My closers freeze up every time they say the new number | `hormozi-offers` | `parts/price-changes.md` | The anchor and pay-in-full routine |
| 113 | It only costs me fifty bucks to deliver and I charge a thousand, I feel like a fraud | `hormozi-offers` | `parts/value-price-margin.md` | Price by worth, not by cost |
| 114 | My calendar is completely full and people keep asking to get in | `hormozi-offers` | `parts/capacity-and-demand.md` | When demand rises, cap supply |
| 115 | I'm sick of doing the work for clients, could I just sell them my system? | `hormozi-offers` | `parts/delivery-and-product.md` | Teach it instead of doing it |
| 116 | Zero customers so far and I'm worried I'll be swamped when it takes off | `hormozi-offers` | `parts/offer-builder.md` | Before the first sale |
| 117 | A third of my clients cause all my headaches, how do I stop signing people like that? | `hormozi-offers` | `parts/market-and-pricing.md` | Find your best customers |
| 118 | We've stopped growing, so I'm thinking of adding a second product line. Is that the right move? | `hormozi-mentor` | - | - |
| 119 | I get sign-ups but hardly anyone sticks around. Is now the time to spend more on marketing? | `hormozi-mentor` | - | - |
| 120 | My agency fills my clients' calendars and they get rich while I collect a retainer. What am I missing? | `hormozi-mentor` | - | - |
| 121 | I run several small ventures and can't tell which to push. Help me figure out what to work on. | `hormozi-mentor` | - | - |
| 122 | I'd like to get my company ready for a buyer in a few years. Where do I begin? | `hormozi-founder` | - | - |
| 123 | Our team ticked off every objective last quarter but sales stayed flat | `hormozi-scale` | `parts/goal-to-plan.md` | Quarterly goals as testable guesses |
| 124 | I sent a couple hundred cold emails and got nothing, cold email is dead | `hormozi-scale` | `parts/growth-walls.md` | Volume x skill x time |
| 125 | We've tapped out our market, Facebook ads stop paying past 50k a month | `hormozi-scale` | `parts/growth-walls.md` | The four levers before calling a market saturated |
| 126 | Should we start selling to enterprise accounts or to solo operators? | `hormozi-scale` | `parts/growth-walls.md` | Five directions to a bigger market |
| 127 | Sales tripled but our margin went from 40% to 15% | `hormozi-scale` | `parts/growth-walls.md` | Why profit gets squeezed as you grow |
| 128 | Thousands of people joined my affiliate program and almost none are promoting | `hormozi-scale` | `parts/partners-and-launches.md` | Keep affiliates active |
| 129 | My book comes out in three months, when do I start talking about it? | `hormozi-scale` | `parts/partners-and-launches.md` | Launch timeline: whisper, tease, shout |
| 130 | I own three gyms and take home less than when I had one | `hormozi-scale` | `parts/scale-service.md` | Prove one location before copying it |
| 131 | Members stop showing up and then quietly cancel, what should my staff be doing every week? | `hormozi-money` | `parts/retention-habits.md` | Five habits of low-churn operators |
| 132 | New clients get buyer's remorse a couple of days after paying | `hormozi-money` | `parts/retention-habits.md` | First 24 hours |
| 133 | I promised course buyers unlimited community access and now it's costing me | `hormozi-money` | `parts/retention-habits.md` | The "free forever" trap |
| 134 | Someone stormed in yelling about a botched order, how should I respond? | `hormozi-money` | `parts/retention-habits.md` | Handling an angry customer |
| 135 | Is it worth building a really expensive VIP version of what I sell? | `hormozi-money` | `parts/lifetime-value.md` | The premium tier rule |
| 136 | Since we added the budget package, fewer people buy the main program | `hormozi-money` | `parts/lifetime-value.md` | Downsell guard rails |
| 137 | We sell winter gear and summers are empty, what could we sell then? | `hormozi-money` | `parts/lifetime-value.md` | Off-season product |
| 138 | We're doing millions in sales and I can barely cover payroll | `hormozi-money` | `parts/cash-flow.md` | When revenue grows and profit shrinks |
| 139 | I have two business ideas and can't tell which one could get bigger | `hormozi-offers` | `parts/market-and-pricing.md` | Size the opportunity |
| 140 | Would doubling my price beat doubling my customer count? | `hormozi-offers` | `parts/price-changes.md` | The three wishes comparison |
| 141 | I want to survey my clients about pricing before I change it | `hormozi-offers` | `parts/price-changes.md` | Find out what buyers would pay |
| 142 | Is being a little cheaper than competitors a good strategy? | `hormozi-offers` | `parts/value-price-margin.md` | Four market positions |
| 143 | Buyers freeze when I show them bronze, silver and gold | `hormozi-offers` | `parts/menu-and-anchors.md` | One product, flexible terms |
| 144 | What would a 100x version of my service look like? | `hormozi-offers` | `parts/menu-and-anchors.md` | The top-option exercise |
| 145 | I run an online store selling jackets and conversions are low | `hormozi-offers` | `parts/physical-products.md` | The Value Equation for a product |
| 146 | People online say my coaching program is a scam, how do I make it legit? | `hormozi-offers` | `parts/delivery-and-product.md` | What makes a course or program legitimate |
| 147 | We get all our customers from referrals, do I even need to bother with social media? | `hormozi-leads` | `parts/content-system.md` | Trust content or reach content |
| 148 | I only have a handful of clients, why would anyone watch my videos? | `hormozi-leads` | `parts/content.md` | Earn the right to speak |
| 149 | A supplement company offered to pay me to mention them to my followers | `hormozi-leads` | `parts/brand.md` | The association test |
| 150 | Should I be building a name for myself or just running offers? | `hormozi-leads` | `parts/brand.md` | Asking now versus building brand |
| 151 | When I tell a client story in a post it falls flat | `hormozi-leads` | `parts/writing.md` | The story skeleton |
| 152 | My draft reads like a textbook, can you make it easier to read? | `hormozi-leads` | `parts/writing.md` | Simplify hard |
| 153 | Another company shows up first when people Google our name | `hormozi-leads` | `parts/paid-ads.md` | Branded search |
| 154 | I've got 2,000 emails from old customers just sitting there | `hormozi-leads` | `parts/outreach.md` | A list promotion once a quarter |
| 155 | Every time I answer one concern the buyer comes up with a different one | `hormozi-sales` | `parts/objection-model.md` | The three layers |
| 156 | The prospect keeps telling me now isn't the right moment because work is crazy | `hormozi-sales` | `parts/objection-model.md` | Time |
| 157 | A lead opened the call by saying she was only gathering info | `hormozi-sales` | `parts/objection-model.md` | Obstacles vs objections |
| 158 | Is there one question I can ask that works whatever excuse they give? | `hormozi-sales` | `parts/objection-model.md` | Three honest all-purpose closes |
| 159 | Customer agreed to sign up, then said his card was in the car and never came back | `hormozi-sales` | `parts/trust-and-payment.md` | Taking payment at the close |
| 160 | Would customers trust me more if I told them which of my products to skip? | `hormozi-sales` | `parts/trust-and-payment.md` | Steer them away from what they don't need |
| 161 | I want appointment setters who can work their way up to closing | `hormozi-sales` | `parts/sales-team-system.md` | The promotion ladder |
| 162 | Half my booked appointments never turn up and I don't know which metric to look at | `hormozi-sales` | `parts/sales-management.md` | The five numbers |
| 163 | I keep telling people I'm a disorganised person, is that hurting me? | `hormozi-founder` | `parts/mindset-exercises.md` | Test the belief |
| 164 | I closed three deals last week and then stopped prospecting again | `hormozi-founder` | `parts/mindset-exercises.md` | Score the effort, not the result |
| 165 | Yesterday was our worst sales day in months, do I need a new strategy? | `hormozi-founder` | `parts/mindset-exercises.md` | Bottom-10% days |
| 166 | I need my full two-hour morning ritual or I get nothing done | `hormozi-founder` | `parts/mindset-exercises.md` | Routines without fragility |
| 167 | I've got a bit saved, do I put it in the market or pay for sales training? | `hormozi-founder` | `parts/skills-and-mindset.md` | Ignorance debt |
| 168 | The guys I grew up with keep saying I'm not the same person anymore | `hormozi-founder` | `parts/people-and-critics.md` | Friends and outgrowing them |
| 169 | My uncle and a business coach are telling me opposite things, who do I believe? | `hormozi-founder` | `parts/people-and-critics.md` | The advice ladder |
| 170 | A promoter pitched me an offshore trust to cut my tax bill | `hormozi-founder` | `parts/personal-money-habits.md` | Questions for anyone selling a tax structure |
| 171 | Our support reps get a flat salary, how do I reward the good ones | `hormozi-team` | `parts/pay-and-incentives.md` | Bonuses tied to customer milestones |
| 172 | I want my ops manager to have skin in the game but she doesn't sell anything | `hormozi-team` | `parts/pay-and-incentives.md` | Variable pay for non-sales roles |
| 173 | I wrote ten core values and nobody remembers them | `hormozi-team` | `parts/culture-and-rewards.md` | Company values as non-negotiables |
| 174 | When someone admits a mistake I come down hard, and now nobody tells me anything | `hormozi-team` | `parts/culture-and-rewards.md` | Reward what you want |
| 175 | A simple task takes my team a week to turn around | `hormozi-team` | `parts/culture-and-rewards.md` | Speed standards |
| 176 | My biggest account is 40% of sales, is that a problem if I want to sell one day | `hormozi-team` | `parts/owner-role.md` | Sellable-business checklist |
| 177 | I'm putting in 80 hours a week and the business isn't growing | `hormozi-team` | `parts/owner-role.md` | Output is volume times leverage |
| 178 | Every product improvement we've ever made was my idea | `hormozi-team` | `parts/operations.md` | A process that improves itself |
| 179 | A company wants to buy us for a big number but half of it is paid later if we hit targets | `hormozi-founder` | `parts/selling-a-business.md` | Headline price versus cash received |
| 180 | I'm exhausted and thinking about cashing out of my company | `hormozi-founder` | `parts/selling-a-business.md` | The seven lenses |
| 181 | The advisor wants a percentage of the whole company value as his fee for the sale | `hormozi-founder` | `parts/selling-a-business.md` | Banker or broker, and the fee basis |
| 182 | People keep asking to pick my brain and I never get to my real work | `hormozi-founder` | `parts/focus-tools.md` | Season of no |
| 183 | I run four small companies and I'm waiting to see which one wins | `hormozi-founder` | `parts/focus-tools.md` | The magic-wand question |
| 184 | The excitement wore off and now I wonder why I started this at all | `hormozi-founder` | `parts/focus-tools.md` | The valley of despair |
| 185 | My freelance income equalled my paycheck this month, can I hand in my notice? | `hormozi-founder` | `parts/leverage-and-paths.md` | The three gates before quitting |
| 186 | A guy I just met wants me in on a joint venture and says I have to decide by Friday | `hormozi-founder` | `parts/deals-and-negotiation.md` | The deal checklist |
| 187 | I can't tell if my startup is failing because of me or because nobody wants it | `hormozi-founder` | `parts/picking-a-business.md` | Idea risk or execution risk |
| 188 | This choice is permanent and I flip my answer every day | `hormozi-founder` | `parts/decisions-and-focus.md` | Set up a one-way decision |
| 189 | We're flat and I can't tell which part of the business is broken | `hormozi-mentor` | `parts/diagnosis.md` | The quick fault finder |
| 190 | What would stop us from being ten times bigger? | `hormozi-mentor` | `parts/diagnosis.md` | The ten-times question |
| 191 | We have a waiting list and I keep turning work away | `hormozi-mentor` | `parts/diagnosis.md` | Short of customers or short of workers |
| 192 | I've got six different things going wrong and no idea which is first | `hormozi-mentor` | `parts/diagnosis.md` | When many problems are one problem |
| 193 | Revenue hasn't moved in three years and I think I know why but keep avoiding it | `hormozi-mentor` | `parts/diagnosis.md` | The stall checklist |
| 194 | Is it too early to add a second channel or a second offer? | `hormozi-mentor` | `parts/diagnosis.md` | One of each until the next stage |
| 195 | Is this problem even worth my time to solve? | `hormozi-mentor` | `parts/priorities.md` | Solve it or drop it |
| 196 | I've got loads of growth ideas and one broken thing I keep ignoring | `hormozi-mentor` | `parts/priorities.md` | Problems before missed opportunities |
| 197 | People keep booking quick calls in the middle of my writing time | `hormozi-team` | `parts/calendar-and-meetings.md` | Maker time and manager time |
| 198 | I only get to work on systems after closing time, is that normal? | `hormozi-team` | `parts/calendar-and-meetings.md` | The owner's week in three stages |
| 199 | How much does our Monday all-hands actually cost us? | `hormozi-team` | `parts/calendar-and-meetings.md` | The meeting cost sum |
| 200 | Our only manufacturer just doubled their minimum order | `hormozi-team` | `parts/vendors-and-weak-points.md` | Vendor risk |
| 201 | A dev shop quoted me 30k to automate a weekly report | `hormozi-team` | `parts/vendors-and-weak-points.md` | The payback sum before automating |
| 202 | Half our weekly report is numbers nobody acts on | `hormozi-team` | `parts/operations.md` | No behaviour change, no data |
| 203 | My team thinks I hover, but I only stay close on the big proposals | `hormozi-team` | `parts/owner-role.md` | Stay in the weeds on the few things that matter |
| 204 | Four of us are starting a company, is 25% each the right split? | `hormozi-team` | `parts/partners-and-equity.md` | Split by what each person brings, on day one |
| 205 | Our sales floor shuts at 5 and all weekend, does that matter? | `hormozi-sales` | `parts/between-calls.md` | Open more slots, sooner |
| 206 | It takes us a few hours to ring someone after they fill in the form | `hormozi-sales` | `parts/between-calls.md` | Answer a new lead in under a minute |
| 207 | My closers just wait around when the calendar is empty | `hormozi-sales` | `parts/between-calls.md` | The off-call list |
| 208 | Is it unfair to give my top seller the hottest leads? | `hormozi-sales` | `parts/between-calls.md` | Best leads to best closers |
| 209 | My reps keep adding their own bits to the pitch and calls now run an hour | `hormozi-sales` | `parts/sales-team.md` | Script creep |
| 210 | I want to pose as a customer and see what my staff actually say | `hormozi-sales` | `parts/sales-management.md` | Installing a new sales process |
| 211 | We pay an outside closing firm a cut, should I build my own team? | `hormozi-sales` | `parts/sales-team-system.md` | Outside sales team or in-house |
| 212 | What share of revenue should go to paying the sales team? | `hormozi-sales` | `parts/sales-team-system.md` | What sales should cost |
| 213 | I need a head of finance but I've never worked with a good one, how do I interview? | `hormozi-team` | `parts/picking-people.md` | Hiring for a skill you do not have |
| 214 | She meets every requirement in the ad but she's weaker than my current two, do I hire? | `hormozi-team` | `parts/picking-people.md` | Raise the average with every hire |
| 215 | Plenty of jobs booked, not enough electricians, what do I pay staff for bringing one in? | `hormozi-team` | `parts/picking-people.md` | When workers are the bottleneck |
| 216 | Everyone on my team knows I'm unhappy with Dave except Dave | `hormozi-team` | `parts/hard-conversations.md` | Say to them what you say about them |
| 217 | I told him to have a better attitude three times and nothing is different | `hormozi-team` | `parts/hard-conversations.md` | Turn labels into actions |
| 218 | He does every step on the checklist and his numbers are still half of everyone else's | `hormozi-team` | `parts/training-and-instructions.md` | The checklist-versus-person test |
| 219 | My stylists take 55% of every ticket and the salon makes nothing | `hormozi-team` | `parts/pay-and-incentives.md` | Undoing a revenue share that eats the profit |
| 220 | My two department heads each think a different customer comes first | `hormozi-team` | `parts/culture-and-rewards.md` | One obsession, one story |
| 221 | Sales are at a record but I have a bad feeling we're about to drop | `hormozi-money` | `parts/customer-numbers.md` | Where revenue is heading |
| 222 | Half my sign-ups are gone in three months, am I buying the wrong customers? | `hormozi-money` | `parts/customer-numbers.md` | Cost of a permanent customer |
| 223 | I sell a course and a coaching programme, which one do the ads point to? | `hormozi-money` | `parts/front-offer.md` | Which offer to put in front |
| 224 | Facebook leads are rubbish, I want to move the budget to another platform | `hormozi-money` | `parts/front-offer.md` | Raise customer value before changing ad platform |
| 225 | My clients are thrilled with the result but won't buy anything more | `hormozi-money` | `parts/upsell-timing.md` | A win opens the next problem |
| 226 | A client made great money with us in month one, then quit after one slow month | `hormozi-money` | `parts/cash-flow.md` | The look-back window |
| 227 | I want a December deal that doesn't discount my main service | `hormozi-money` | `parts/attraction-offers.md` | Splinter offer |
| 228 | I'm the only one who ever posts in my members' group | `hormozi-money` | `parts/customer-community.md` | Hub and spoke versus web |
| 229 | My clips get thousands of views and my enquiries have dropped | `hormozi-leads` | `parts/content-buyers.md` | Stay on the buyer's topic, or one step beside it |
| 230 | I've been posting for two months and only a dozen people watch each one | `hormozi-leads` | `parts/content-buyers.md` | Early content nurtures; outreach brings the leads |
| 231 | How can I make offers to followers without turning my feed into adverts? | `hormozi-leads` | `parts/content-selling.md` | Give in public, sell in private |
| 232 | What do I say in the first 20 seconds of a teaching video? | `hormozi-leads` | `parts/content-system.md` | Open with proof, promise, plan |
| 233 | Most of my followers are on one app but my sales come from another | `hormozi-leads` | `parts/content-system.md` | Score each platform |
| 234 | A big show invited me on but their audience isn't really my customer | `hormozi-leads` | `parts/brand.md` | Judge a pairing by your ideal buyers |
| 235 | People follow me for me, so why would I stick to one topic? | `hormozi-leads` | `parts/personal-brand.md` | One central pillar |
| 236 | My best customers all do something the others don't, how do I turn that into a method? | `hormozi-leads` | `parts/writing.md` | Build a framework from common factors |
| 237 | My clients book one appointment at a time and I want them on a full programme | `hormozi-sales` | `parts/diagnostic-sale.md` | The diagnostic sale |
| 238 | Everyone chooses my three-month option over the twelve-month one | `hormozi-sales` | `parts/diagnostic-sale.md` | Price by the goal, not by the package length |
| 239 | New patients feel great after the first treatment and never book the full course | `hormozi-sales` | `parts/diagnostic-sale.md` | Sell at the moment of greatest need |
| 240 | What are the first twenty seconds of a sales call supposed to sound like? | `hormozi-sales` | `parts/call-setup-and-opening.md` | Open with promise, proof, plan |
| 241 | I charge 150 an hour for a first consult, is that holding me back? | `hormozi-sales` | `parts/call-setup-and-opening.md` | Free sales call, qualified on ability to pay |
| 242 | When I answer an objection it comes across like I'm arguing | `hormozi-sales` | `parts/reframe-and-questions.md` | Acknowledge, associate, ask |
| 243 | A prospect asked which certifications we hold and we don't have that one | `hormozi-sales` | `parts/reframe-and-questions.md` | Ask about the question first |
| 244 | The buyer told me to check back in six months because they have other priorities | `hormozi-sales` | `parts/objection-model.md` | Come back to me in a few months |
| 245 | I attend every conference and my business looks the same afterwards | `hormozi-founder` | `parts/learning-and-practice.md` | What counts as learning |
| 246 | My hands shake before every pitch, how many times should I run it? | `hormozi-founder` | `parts/learning-and-practice.md` | How much to prepare |
| 247 | The program I paid for was useless, it just doesn't fit my niche | `hormozi-founder` | `parts/learning-and-practice.md` | Five stances of a learner |
| 248 | I thought I'd be profitable by now, why is this so slow? | `hormozi-founder` | `parts/hard-seasons.md` | The price tag |
| 249 | Good salespeople just don't exist in my town | `hormozi-founder` | `parts/hard-seasons.md` | From complaint to skill gap |
| 250 | I always wreck things right when they start going well | `hormozi-founder` | `parts/self-talk-tools.md` | Logic, evidence, usefulness |
| 251 | A big creator mocked my company in a video, do I hit back? | `hormozi-founder` | `parts/attacks-and-circles.md` | The four boxes |
| 252 | What can I build that a rival can't just copy next month? | `hormozi-founder` | `parts/competitive-advantage.md` | Thirteen kinds of lasting advantage |
| 253 | A member emailed asking for her money back, should I argue or just pay it? | `hormozi-money` | `parts/cancellations-and-complaints.md` | Cancel and refund are different moments |
| 254 | Half my software accounts only use one feature and I'm scared they'll notice | `hormozi-money` | `parts/cancellations-and-complaints.md` | The proactive downgrade |
| 255 | We double-booked a client's wedding slot, what do we owe them beyond the refund? | `hormozi-money` | `parts/cancellations-and-complaints.md` | When the business got it wrong |
| 256 | I run five live calls a week in my membership and people still leave | `hormozi-money` | `parts/community-and-events.md` | You can deliver too much |
| 257 | Our annual retreat was amazing and then a bunch of members quit | `hormozi-money` | `parts/community-and-events.md` | Events that keep people |
| 258 | I build decks, once it's built the customer never needs me again | `hormozi-money` | `parts/repeat-buying.md` | Repeat buying without a subscription |
| 259 | My agency clients love us in a good month and fire us after one slow month | `hormozi-money` | `parts/continuity.md` | The look-back window |
| 260 | Most members drop off around the fourth payment, can a perk fix that? | `hormozi-money` | `parts/retention-habits.md` | Unlockables and milestones |
| 261 | Our early clients have been with us for years but everyone we signed lately quits | `hormozi-offers` | `parts/customer-fit.md` | The revolving door |
| 262 | A third of my clients shut their business down every year, so they cancel | `hormozi-offers` | `parts/customer-fit.md` | Churn built into the market |
| 263 | Tiny shops sign a 12 month deal with me and drop out by month three | `hormozi-offers` | `parts/customer-fit.md` | Price to the buyer's worst month |
| 264 | People sign up for my course and then get stuck on the first module | `hormozi-offers` | `parts/product-improvement.md` | Build for the least skilled user |
| 265 | My customers are hiring their own team to replace my agency | `hormozi-offers` | `parts/service-models.md` | The in-house handover offer |
| 266 | A rival copied my program and is charging less, do I match them? | `hormozi-offers` | `parts/price-changes.md` | When a rival copies and undercuts |
| 267 | A refund on a job this costly would sink me, what can I promise instead? | `hormozi-offers` | `parts/guarantees.md` | Size the guarantee by net sales |
| 268 | Every chair is booked solid and I still take home very little | `hormozi-offers` | `parts/value-price-margin.md` | Test the smallest unit at full capacity |
| 269 | If I doubled my ad budget I think we'd fall apart, is that a marketing problem? | `hormozi-mentor` | `parts/constraint-loop.md` | First triage: customers or capacity |
| 270 | Our calendar is full every week but there's nothing left to pay another hire | `hormozi-mentor` | `parts/constraint-loop.md` | Fully booked and still thin on profit |
| 271 | Why can't we just do more of what's already working? | `hormozi-mentor` | `parts/constraint-loop.md` | The do-more loop |
| 272 | I can't get technicians and my competitors undercut me on price | `hormozi-mentor` | `parts/constraint-loop.md` | Follow the chain back |
| 273 | A new competitor just launched, should I rebuild my product? | `hormozi-mentor` | `parts/constraint-loop.md` | Complaint or constraint |
| 274 | Only 20,000 people live near me, is one way of getting customers enough? | `hormozi-mentor` | `parts/constraint-loop.md` | Small-town exception to one channel |
| 275 | I've got six goals for this year and they all feel equally important | `hormozi-mentor` | `parts/priorities.md` | The one-certain-win question |
| 276 | I changed my script once and sales calls are still bad | `hormozi-mentor` | `parts/priorities.md` | Overwhelm the constraint |
| 277 | A much bigger chance than my current company just landed, how do I weigh it? | `hormozi-founder` | `parts/opportunity-filters.md` | List the need-to-believes |
| 278 | I run a studio, a course and an app and I'm losing money overall | `hormozi-founder` | `parts/opportunity-filters.md` | Profit by line |
| 279 | My team groans every time I come in with a new idea | `hormozi-founder` | `parts/lessons-ideas-and-pace.md` | The parked ideas list |
| 280 | A rival opened three locations this year and I'm panicking about keeping pace | `hormozi-founder` | `parts/lessons-ideas-and-pace.md` | The rush is mostly made up |
| 281 | How do I tell if quitting this is smart or just giving up? | `hormozi-founder` | `parts/push-or-pivot.md` | The must-be-true list |
| 282 | I've got a few business ideas and can't afford to test them all | `hormozi-founder` | `parts/choosing-a-model.md` | The kill question |
| 283 | Everything in my company runs through me, could anyone ever buy it? | `hormozi-founder` | `parts/business-value.md` | Three kinds of key-person risk |
| 284 | The agency my cousin recommended swears they can handle our launch day | `hormozi-founder` | `parts/deals-and-negotiation.md` | Vendor checks before a big event or launch |
| 285 | I spend ages tuning my close rate, is that the best use of time? | `hormozi-scale` | `parts/reach-and-channels.md` | Capped tweaks versus uncapped reach |
| 286 | Our old headline still beats everything the new marketer writes | `hormozi-scale` | `parts/reach-and-channels.md` | The 70/20/10 reuse split |
| 287 | My ad account was shut down and sales fell in half | `hormozi-scale` | `parts/reach-and-channels.md` | When to add a second channel |
| 288 | My staff each have a different top project and none get finished | `hormozi-scale` | `parts/one-priority.md` | One priority, the whole team on it |
| 289 | We sold holiday vouchers and the buyers just used them themselves | `hormozi-scale` | `parts/referral-plays.md` | The gift card play |
| 290 | Can I give a discount to anyone who leaves us a five-star review? | `hormozi-scale` | `parts/referral-plays.md` | Rewards for reviews |
| 291 | The physio next door sent me one patient and then went quiet | `hormozi-scale` | `parts/partner-deals.md` | The first referral is a trial |
| 292 | A YouTuber offered to promote us for 10% of the company | `hormozi-scale` | `parts/audience-partners.md` | Splitting ownership with a promoter |
| 293 | I opened shop two and now shop one is slipping | `hormozi-scale` | `parts/scale-service.md` | The second-site test |
| 294 | Do the top firms in my trade also lose this many customers? | `hormozi-scale` | `parts/growth-walls.md` | Feature or bug |
| 295 | I hired one salesperson, they flopped, and I can't tell if my script is the problem | `hormozi-sales` | `parts/sales-hiring-and-training.md` | Before the first hire |
| 296 | My brand-new appointment setter fills the calendar with people who never turn up | `hormozi-sales` | `parts/sales-hiring-and-training.md` | Ramp gates |
| 297 | Do I pay the people who book calls per appointment or per sale? | `hormozi-sales` | `parts/sales-pay.md` | Pay on closed sales |
| 298 | How do I figure out the right commission amount per deal? | `hormozi-sales` | `parts/sales-pay.md` | Set commission backwards |
| 299 | A prospect had a good call, said they'd think, and has ignored me for three weeks | `hormozi-sales` | `parts/pipeline-and-follow-up.md` | The four-rung follow-up |
| 300 | Someone skipped their appointment, should I bother reaching out again? | `hormozi-sales` | `parts/pipeline-and-follow-up.md` | No-shows |
| 301 | Our callers dial all day and hardly anyone answers | `hormozi-sales` | `parts/setting-and-qualifying.md` | Setter numbers: cause and fix |
| 302 | I tell my rep to have more energy and it never changes anything | `hormozi-sales` | `parts/sales-drills-and-manager-day.md` | Feedback a camera could record |
| 303 | My sales are all done by phone and delivery is hands-on, is three to one enough? | `hormozi-money` | `parts/afford-to-grow.md` | The ratio by how manual the business is |
| 304 | Rivals keep bidding more than me for the same audience | `hormozi-money` | `parts/afford-to-grow.md` | Model versus method |
| 305 | Every ad sale just pays back the ad, so I can't buy more ads | `hormozi-money` | `parts/afford-to-grow.md` | Raise the price when customers are too few |
| 306 | Each new quarterly customer costs me cash for months | `hormozi-money` | `parts/afford-to-grow.md` | First-day cash for a cheap subscription |
| 307 | A client wants to pay tiny instalments and I worry they'll stop | `hormozi-money` | `parts/cash-tactics.md` | The start-when-paid plan |
| 308 | Lots of my subscription charges get declined | `hormozi-money` | `parts/cash-tactics.md` | Backup payment method |
| 309 | Could I trade classes for cleaning instead of paying? | `hormozi-money` | `parts/cash-tactics.md` | Swap what you sell for what you need |
| 310 | My technicians finish the job and leave without offering anything else | `hormozi-money` | `parts/upsell-timing.md` | Sell the second job while on site |
| 311 | My receptionist's work is half done by a chatbot now, do I let her go? | `hormozi-team` | `parts/ai-and-automation.md` | When a role is automated |
| 312 | I asked the AI to write my emails and they came out bland and generic | `hormozi-team` | `parts/ai-and-automation.md` | Train an AI like a new employee |
| 313 | Our software and AI subscriptions keep growing but revenue is flat | `hormozi-team` | `parts/ai-and-automation.md` | Delete before you automate |
| 314 | I'm nervous about giving an AI helper access to my bank and inbox | `hormozi-team` | `parts/ai-and-automation.md` | Limits, not avoidance |
| 315 | My store manager phones me for every refund decision | `hormozi-team` | `parts/handing-over.md` | Hand off decisions with rules and a limit |
| 316 | Patients insist on seeing me and not my associates | `hormozi-team` | `parts/handing-over.md` | Split the expert's delivery |
| 317 | We have three brands, should design and dev sit in one central team? | `hormozi-team` | `parts/structure-and-projects.md` | Shared specialists answer to the unit that pays for them |
| 318 | My co-owner has checked out and I want a fair way to buy him out or be bought out | `hormozi-team` | `parts/partners-and-equity.md` | Three ways out of a mismatch |
| 319 | I clean windows, how do I get the rest of the road as customers? | `hormozi-leads` | `parts/first-customer-plays.md` | One free customer opens the street |
| 320 | She told me she already uses a bookkeeper, is that a dead end? | `hormozi-leads` | `parts/first-customer-plays.md` | When they already have someone |
| 321 | I've got 3,000 subscribers and haven't written to them since 2024 | `hormozi-leads` | `parts/email-list.md` | Starting after a long silence |
| 322 | Half my webinar registrants never turn up | `hormozi-leads` | `parts/webinar-funnels.md` | Show-up sequence |
| 323 | One of our ads is crushing it, should I just leave it alone? | `hormozi-leads` | `parts/ad-making.md` | Squeeze a winner before hunting a new one |
| 324 | We can't spend more than a few hundred a day before returns collapse | `hormozi-leads` | `parts/ad-profit.md` | Awareness levels and the spending ceiling |
| 325 | I have 200 Google reviews and none are on my site | `hormozi-leads` | `parts/proof.md` | Four traits of strong proof |
| 326 | The only button on my page is "book a call" and hardly anyone fills it in | `hormozi-leads` | `parts/landing-pages.md` | A reason to opt in |
| 327 | Thousands follow me but when I ask them to do something, nobody does | `hormozi-leads` | `parts/influence.md` | Four sources of influence |
| 328 | Anyone can crank out posts with AI now, is my content still worth making? | `hormozi-leads` | `parts/influence.md` | Which content AI copies first |
| 329 | Is it worth doing live streams or should I stick to clips? | `hormozi-leads` | `parts/influence.md` | The format ladder: short, long, live |
| 330 | I'm too busy serving clients to film anything | `hormozi-leads` | `parts/content-from-customers.md` | Build proof into delivery |
| 331 | The business only sells when I'm the one in the videos | `hormozi-leads` | `parts/content-from-customers.md` | Proof without the founder's face |
| 332 | My workshop got great feedback but zero sign-ups | `hormozi-leads` | `parts/content-selling.md` | Teach 'about', sell 'how' |
| 333 | A startup wants to give me shares to promote their app | `hormozi-leads` | `parts/personal-brand.md` | Four ways to earn from an audience |
| 334 | My followers are mostly beginners who can't pay my prices | `hormozi-leads` | `parts/content-buyers.md` | Grow the too-small into buyers |
| 335 | Nine of my last ten buyers said yes on the first ask, so do I need more objection scripts? | `hormozi-sales` | `parts/discovery-pitch-and-voice.md` | Where to look when the close rate is low |
| 336 | The prospect just says "things are slow" and I can't get anything concrete | `hormozi-sales` | `parts/discovery-pitch-and-voice.md` | The dig-deeper loop |
| 337 | I rush and mumble when I get to the number | `hormozi-sales` | `parts/discovery-pitch-and-voice.md` | Saying the price |
| 338 | My rep races through the script, how do I slow them down? | `hormozi-sales` | `parts/discovery-pitch-and-voice.md` | Five voice controls |
| 339 | I want one recording that answers the questions everyone asks before we talk | `hormozi-sales` | `parts/pre-call-video-and-quoting.md` | The sales video outline |
| 340 | I email the estimate after the site visit and then they go silent | `hormozi-sales` | `parts/pre-call-video-and-quoting.md` | Quote live and fast |
| 341 | My online class goes on for hours and hardly anyone buys at the end | `hormozi-sales` | `parts/webinar-selling.md` | The 45-minute outline |
| 342 | I answer the same pre-sale questions in my inbox a hundred times a week | `hormozi-sales` | `parts/webinar-selling.md` | The question block |
| 343 | We wrote a great strategy in January and none of it has happened | `hormozi-team` | `parts/leaders-and-standards.md` | A plan nobody carries out |
| 344 | If I let her go there's nobody to cover her work | `hormozi-team` | `parts/leaders-and-standards.md` | An empty seat beats a poor fit |
| 345 | Our second shop is always behind the first one, what's wrong with that team? | `hormozi-team` | `parts/leaders-and-standards.md` | Start with the leader |
| 346 | We hired a head of operations who starts Monday. What should I prepare? | `hormozi-team` | `parts/leaders-and-standards.md` | Bringing in a senior person: two plans |
| 347 | Is a $15k recruiter fee crazy for one technician? | `hormozi-team` | `parts/recruiting-budget-and-sources.md` | What a filled seat is worth |
| 348 | I need thirty door knockers by summer and they'd be paid only on sales | `hormozi-team` | `parts/recruiting-budget-and-sources.md` | Hiring commission-only reps fast |
| 349 | Keen beginner or the person with ten years behind them? | `hormozi-team` | `parts/picking-people.md` | Hire whoever costs least to bring up to standard |
| 350 | What cut of the branch's profit should the branch manager get? | `hormozi-team` | `parts/pay-and-incentives.md` | Profit share for a site manager |
| 351 | We grew too fast, I hired friends, and now I can't pay everyone | `hormozi-team` | `parts/hard-conversations.md` | Lay-offs when the mistake was the owner's |
| 352 | My manager says the rollout needs half a year and I think that's slow | `hormozi-team` | `parts/culture-and-rewards.md` | The faster push |
| 353 | Four in five of my members stay each month, is that good or bad? | `hormozi-money` | `parts/retention-stages.md` | Monthly retention yardsticks |
| 354 | Half my new members are gone within 60 days | `hormozi-money` | `parts/retention-stages.md` | Cancellations by time as a customer |
| 355 | I've tried every retention trick and my course still loses people | `hormozi-money` | `parts/retention-stages.md` | Tactics have a ceiling |
| 356 | New diners come once and we never see them again | `hormozi-money` | `parts/local-regulars.md` | First-visit routine |
| 357 | My barbershop clients never book their next cut before leaving | `hormozi-money` | `parts/local-regulars.md` | Book the next visit first |
| 358 | The shop down the road has 2,000 Google reviews and I have 40 | `hormozi-money` | `parts/local-regulars.md` | Reviews at the moment of payment |
| 359 | Old customers spend more each year even though a few left, how do I measure that? | `hormozi-money` | `parts/lifetime-value.md` | Two retention numbers |
| 360 | My client runs four campaigns a year and I only quote one at a time | `hormozi-money` | `parts/repeat-buying.md` | Bid for the year's projects |
| 361 | A client quit this morning and now I'm short with everyone | `hormozi-founder` | `parts/toughness-and-trade-offs.md` | Four parts of mental toughness |
| 362 | I made a bad call, lost a chunk of savings, and keep replaying it | `hormozi-founder` | `parts/toughness-and-trade-offs.md` | Contain the first hit |
| 363 | Sometimes I think I'd be happier if I'd kept my old job | `hormozi-founder` | `parts/toughness-and-trade-offs.md` | Accept the trade |
| 364 | I only have a few hundred dollars, where should I put it? | `hormozi-founder` | `parts/skill-buying.md` | The skill-buying ladder |
| 365 | My mentor keeps telling me to "have more presence" and I don't know what to do with that | `hormozi-founder` | `parts/skill-buying.md` | The teacher test |
| 366 | My co-founder told me something private, how do I show I can be trusted? | `hormozi-founder` | `parts/attacks-and-circles.md` | Trust as a working test |
| 367 | I call us an agency but it's just me and two clients, and it feels fake | `hormozi-founder` | `parts/attacks-and-circles.md` | Plain facts, not posture |
| 368 | I do the fun parts every day but never the follow-ups | `hormozi-founder` | `parts/hard-seasons.md` | The discipline test |
| 369 | Every time we roll out a new script the team's numbers drop for weeks | `hormozi-scale` | `parts/one-priority.md` | The cost of changing a process people run |
| 370 | I've got a notebook full of ideas and no clue which one to hand my team | `hormozi-scale` | `parts/one-priority.md` | Score the idea list |
| 371 | I run two ads on Facebook, should I start on TikTok too? | `hormozi-scale` | `parts/reach-and-channels.md` | The order of more in ads |
| 372 | Nearly all my bookings come through one marketplace app | `hormozi-scale` | `parts/reach-and-channels.md` | Your own channel, or someone else's tap |
| 373 | We sell to big companies and they never recommend us to anyone | `hormozi-scale` | `parts/referral-plays.md` | When referrals can carry growth, and when they cannot |
| 374 | Mortgage brokers could send me work but a small kickback doesn't interest them | `hormozi-scale` | `parts/partner-deals.md` | Make the referrer look good, then win the whole office |
| 375 | We paid for a stand at an expo and got almost nothing from it | `hormozi-scale` | `parts/events-and-booths.md` | The booth play |
| 376 | I need a general manager but their salary is more than half my profit | `hormozi-scale` | `parts/growth-walls.md` | The hardest stretch: past the first million |
| 377 | Reps spend the whole first call explaining the basics, how do I fix that? | `hormozi-leads` | `parts/video-funnels.md` | The hours-of-information rule |
| 378 | Should the video on my sign-up page be the long one or the short one? | `hormozi-leads` | `parts/video-funnels.md` | Short before a step, long after it |
| 379 | There are about 80 property managers in my town and I want all of them | `hormozi-leads` | `parts/outreach-plays.md` | A small named market gets visits, not cold email |
| 380 | Someone just filled in my form, what's the first thing I say on the phone? | `hormozi-leads` | `parts/outreach-plays.md` | Calling a fresh opt-in to book a visit |
| 381 | My dashboard says ads lose money but the bank account says otherwise | `hormozi-leads` | `parts/ad-profit.md` | When the ad numbers cannot both be true |
| 382 | I'm running ads up to an event date, how do I split the budget across the weeks? | `hormozi-leads` | `parts/ad-profit.md` | Spend shape for a dated launch |
| 383 | Look over this email before I send it and tell me what's missing | `hormozi-leads` | `parts/ad-angles.md` | The copy pre-flight checklist |
| 384 | We're an air-con firm, what do we say to people outside summer? | `hormozi-leads` | `parts/seasonal-promotions.md` | The before, during, after season loop |
| 385 | There's nothing that makes us different from the shop down the road | `hormozi-offers` | `parts/ways-to-win.md` | Pick one way to win |
| 386 | Buyers just line up our day rates and take the lowest | `hormozi-offers` | `parts/ways-to-win.md` | Escape the shared unit |
| 387 | Could I sell an optional protection plan at checkout? | `hormozi-offers` | `parts/risk-reversal.md` | A guarantee sold as a paid extra |
| 388 | Nine out of ten people I pitch say yes, is that a problem? | `hormozi-offers` | `parts/pricing-tools.md` | Close rate as a pricing gauge |
| 389 | People in my area just don't have that kind of money | `hormozi-offers` | `parts/pricing-tools.md` | "Nobody here can afford it" |
| 390 | Friday nights are packed and Tuesdays are dead | `hormozi-offers` | `parts/capacity-and-demand.md` | Peak-time pricing |
| 391 | My team is maxed out, do I turn up the ads or recruit first? | `hormozi-offers` | `parts/capacity-and-demand.md` | Add capacity before demand |
| 392 | I want to move to larger accounts but can't afford the revenue drop | `hormozi-offers` | `parts/customer-fit.md` | Moving to better customers in phases |
| 393 | My boss matched nothing, but I have a job offer elsewhere. Do I mention it? | `hormozi-founder` | `parts/deal-moves.md` | Build the fallback, then show it or keep it private |
| 394 | The agency wants a cut of my sales instead of a retainer. Good idea? | `hormozi-founder` | `parts/deal-moves.md` | Six levels of getting paid |
| 395 | My managers all voted to shut down the outbound team after four slow months | `hormozi-founder` | `parts/decision-drills.md` | When the owner overrules the room |
| 396 | I've spent a month picking between two scheduling apps | `hormozi-founder` | `parts/decision-drills.md` | The undo-cost rule |
| 397 | We wrote five company goals for next year and I can't rank them | `hormozi-founder` | `parts/focus-practice.md` | One objective for the year |
| 398 | I want a new truck but don't want to touch my reserve | `hormozi-founder` | `parts/money-rules.md` | Pay for wants with new money |
| 399 | New technicians are still three months from ready. Should I cut the service down so we can keep selling? | `hormozi-founder` | `parts/push-or-pivot.md` | The waiting period of a slow fix |
| 400 | Everyone messages me for the audit but I keep pushing my membership | `hormozi-founder` | `parts/opportunity-filters.md` | The unpushed request |
| 401 | My clients message at all hours, do I hire juniors to answer quickly or keep it to me once a day? | `hormozi-offers` | `parts/offer-builder.md` | Fast answers or expert answers |
| 402 | How do I check nothing is missing from my package? | `hormozi-offers` | `parts/offer-builder.md` | The coverage check |
| 403 | I can only do one thing by hand for each client, what should it be? | `hormozi-offers` | `parts/offer-builder.md` | Where to spend the one or two costly items |
| 404 | A local shop would give my clients a free sample, how do I set that up as an extra? | `hormozi-offers` | `parts/offer-enhancers.md` | Partner bonuses |
| 405 | If I promise refunds and more people claim, am I still ahead? | `hormozi-offers` | `parts/guarantees.md` | The sum |
| 406 | I want a no-refund policy without scaring buyers off | `hormozi-offers` | `parts/guarantees.md` | All sales final |
| 407 | What do I say about our refund promise when someone is on the fence? | `hormozi-offers` | `parts/guarantees.md` | Offer the unconditional guarantee like a trial |
| 408 | Could I give a two-week refund and also a bigger promise at three months? | `hormozi-offers` | `parts/guarantees.md` | Stack two guarantees |
| 409 | My guarantee sounds like everybody else's, give me a better title for it | `hormozi-offers` | `parts/guarantees.md` | Tips |
| 410 | How many weeks should I run the same ad picture before swapping it? | `hormozi-offers` | `parts/offer-enhancers.md` | How often |
| 411 | 300 people grabbed my guide and I don't think any of them read it | `hormozi-leads` | `parts/lead-magnets.md` | Find where the magnet breaks |
| 412 | I run a plumbing firm, I can't see what I'd even give away | `hormozi-leads` | `parts/lead-magnets.md` | Draft one of each before choosing |
| 413 | I've got six title ideas for my checklist, how do I pick one? | `hormozi-leads` | `parts/lead-magnets.md` | Run it as a knockout |
| 414 | My free posture check is only on Monday mornings and no one books | `hormozi-leads` | `parts/lead-magnets.md` | 5. Make it easy to consume |
| 415 | My newsletter goes to 4,000 people, is that outreach or content? | `hormozi-leads` | `parts/outreach.md` | Which box is it? |
| 416 | My trial clients finish next week and one says she's not staying | `hormozi-leads` | `parts/outreach.md` | Moving a free client to paid |
| 417 | I want to offer a refund promise but only if they pay in one go | `hormozi-leads` | `parts/outreach.md` | Two ways to pay, one with a guarantee |
| 418 | I hate being on camera, can I just call strangers instead? | `hormozi-leads` | `parts/cold-outreach.md` | Is cold outreach right for this business? |
| 419 | What message do I leave when a prospect doesn't pick up? | `hormozi-leads` | `parts/cold-outreach.md` | Leaving a voicemail |
| 420 | Should I write each DM myself or blast a template? | `hormozi-leads` | `parts/cold-outreach.md` | Making and sending are separate choices |
| 421 | My three callers burn through every list I hand them | `hormozi-leads` | `parts/cold-outreach.md` | Benchmarks to work toward |
| 422 | My week was boring, what could I possibly make a video about? | `hormozi-leads` | `parts/content.md` | The calendar look-back |
| 423 | I put hours into that video and it got nothing, what went wrong? | `hormozi-leads` | `parts/content.md` | When a piece falls flat, check three things in order |
| 424 | How do I know a post is worth publishing? | `hormozi-leads` | `parts/content.md` | The pass-it-on test |
| 425 | At what point in a podcast episode do I mention my service? | `hormozi-leads` | `parts/content.md` | Where a built-in ask goes |
| 426 | Do I point viewers to my free guide or my paid package? | `hormozi-leads` | `parts/content.md` | What to ask for |
| 427 | Is it fine to queue up a month of posts in one go? | `hormozi-leads` | `parts/content.md` | Post by hand if you can |
| 428 | My reports say content brings zero leads, can I drop it? | `hormozi-leads` | `parts/content.md` | Content lifts every other channel |
| 429 | I want to look at other firms' ads before making my first one, what do I look for? | `hormozi-leads` | `parts/paid-ads.md` | Study before you write |
| 430 | How do I make homeowners in my town stop scrolling? | `hormozi-leads` | `parts/paid-ads.md` | Call-outs (ways to stop the right person) |
| 431 | All my ads say the same thing about my service, how do I vary them? | `hormozi-leads` | `parts/paid-ads.md` | Build angles with the three lists |
| 432 | I ran ten ads, nine flopped and I'm down overall | `hormozi-leads` | `parts/ad-profit.md` | The test lost money overall. Now what? |
| 433 | Rivals keep outbidding me for the same customers | `hormozi-leads` | `parts/ad-profit.md` | Is it the ads or the business model? |
| 434 | It takes months to earn back what I spend getting a customer from ads | `hormozi-leads` | `parts/ad-profit.md` | The cash gap |
| 435 | Loads of calls from my ads and hardly anyone signs up | `hormozi-leads` | `parts/ad-profit.md` | Find the broken link |
| 436 | One of my videos blew up, can I put money behind it? | `hormozi-leads` | `parts/ad-profit.md` | Turn strong free posts into ads |
| 437 | I only have room for eight new clients a month, what do I spend? | `hormozi-leads` | `parts/ad-profit.md` | Budgeting |
| 438 | My helpers never suggest anything extra to shoppers, can you build them a list? | `hormozi-money` | `parts/upsells.md` | Build the menu |
| 439 | Customers grab the basic version and skip the package with both items | `hormozi-money` | `parts/upsells.md` | Get people to buy both |
| 440 | Since I added instalments hardly anyone pays the whole amount on day one | `hormozi-money` | `parts/downsells.md` | Check that plans are earning |
| 441 | A client on instalments is happy, how do I get the balance sooner? | `hormozi-money` | `parts/downsells.md` | Keep the prepay saving open |
| 442 | Someone signed up for my free month and never showed up | `hormozi-money` | `parts/downsells.md` | During and after |
| 443 | Would a tiny first-month charge be better than free? | `hormozi-money` | `parts/downsells.md` | Two simpler versions |
| 444 | My ad says join the club and nobody clicks | `hormozi-money` | `parts/continuity-offers.md` | Lead with the bonus |
| 445 | Most buyers take my six-week course on its own and few join monthly | `hormozi-money` | `parts/continuity-offers.md` | Pricing the choice |
| 446 | If I give two months free, when should they get them? | `hormozi-money` | `parts/continuity-offers.md` | How to run each one |
| 447 | I want the price to drop once someone has been with me half a year | `hormozi-money` | `parts/continuity-offers.md` | The earned lower rate |
| 448 | I want to keep calling each day until I book a set number, how do I pick it | `hormozi-scale` | `parts/scale-leads.md` | How to set it up |
| 449 | have I squeezed everything out of Facebook yet or should I move on | `hormozi-scale` | `parts/scale-leads.md` | When More and Better are used up |
| 450 | version B is ahead after two days, can I call it | `hormozi-scale` | `parts/scale-leads.md` | Test rules |
| 451 | all the leads depend on me, how do I get other people bringing them in | `hormozi-scale` | `parts/lead-getters.md` | The leverage ladder |
| 452 | clients say they're happy but seem reluctant to recommend us | `hormozi-scale` | `parts/lead-getters.md` | What a referral costs the customer |
| 453 | is $50 off enough to get people to bring someone | `hormozi-scale` | `parts/lead-getters.md` | Size the reward from what a customer costs now |
| 454 | can each person who signs up get a voucher to pass on to a mate | `hormozi-scale` | `parts/lead-getters.md` | The gift card at sign-up |
| 455 | we need more callers but it takes forever to bring one on | `hormozi-scale` | `parts/lead-getters.md` | Both sides must grow together |
| 456 | agencies want five grand a month and I don't have that | `hormozi-scale` | `parts/agencies.md` | Who should use an agency at all |
| 457 | what percentage should beginner and top affiliates get | `hormozi-scale` | `parts/affiliates.md` | Set the commission |
| 458 | should partners give my workshop away or charge for it | `hormozi-scale` | `parts/affiliates.md` | Three ways to integrate |
| 459 | I spent $500 signing up each promoter, is that paying off | `hormozi-scale` | `parts/affiliates.md` | Is an affiliate worth it? |
| 460 | if I add ten promoters a month, does revenue climb forever | `hormozi-scale` | `parts/affiliates.md` | The limit on stacking |
| 461 | It's me and three contractors, so where does that put me on the growth map? | `hormozi-scale` | `parts/stage-roadmap.md` | Place the business |
| 462 | Walk me through each phase a company goes through as headcount rises | `hormozi-scale` | `parts/stage-roadmap.md` | The ten stages |
| 463 | Should I set up department budgets now even though there are only four of us? | `hormozi-scale` | `parts/stage-roadmap.md` | Fix the stage you are in before the next one |
| 464 | We just took on our first two staff, does that mean we've levelled up? | `hormozi-scale` | `parts/stage-roadmap.md` | Ways people misplace themselves |
| 465 | We make a lot of money with only three people, so which stage are we? | `hormozi-scale` | `parts/stage-roadmap.md` | How this sits beside the revenue stages |
| 466 | Which growth stage am I in if I've had a name and logo for months but nobody has tried it? | `hormozi-scale` | `parts/stages-0-2-starting.md` | Stage 0: Improvise |
| 467 | Ten friends love my free version, what stage is that and what comes next? | `hormozi-scale` | `parts/stages-0-2-starting.md` | Stage 1: Monetize |
| 468 | One month I'm slammed and the next I'm empty, and it's only me | `hormozi-scale` | `parts/stages-0-2-starting.md` | Stage 2: Advertise |
| 469 | My job listing has been up three weeks and only two people replied | `hormozi-scale` | `parts/stage-3-stabilize.md` | Write the job post like an ad |
| 470 | I've got 100 CVs, how do I decide who to call | `hormozi-scale` | `parts/stage-3-stabilize.md` | Sort applications against a written list |
| 471 | We keep forgetting to send invoices and some people never pay | `hormozi-scale` | `parts/stage-3-stabilize.md` | Money in, money out |
| 472 | There are seven of us and every client wants something different | `hormozi-scale` | `parts/stage-4-prioritize.md` | Choose, then re-aim everything |
| 473 | Half the people who book a call never come, should I train my closers | `hormozi-scale` | `parts/stage-4-prioritize.md` | Work on attendance before closing skill |
| 474 | How do I turn 0 to 10 survey answers into one score | `hormozi-scale` | `parts/stage-4-prioritize.md` | Three simple customer scores |
| 475 | What policies do I need to write down for my team of eight | `hormozi-scale` | `parts/stage-4-prioritize.md` | Write the rules down |
| 476 | We made a profit but the bank account went down | `hormozi-scale` | `parts/stage-4-prioritize.md` | See the money two ways |
| 477 | There are fifteen of us, customers love us, and there's nothing left to sell them | `hormozi-scale` | `parts/stage-5-productize.md` | Find the second product: eight ways |
| 478 | They said no to the upgrade once, can I ask again later | `hormozi-scale` | `parts/stage-5-productize.md` | Plan up to five moments to offer it |
| 479 | My best technician wants to be team lead, how do I test that | `hormozi-scale` | `parts/stage-5-productize.md` | Promote on proof, not convenience |
| 480 | We're 35 people, busier than ever, and profit hasn't moved | `hormozi-scale` | `parts/stage-6-optimize.md` | Stage 6: Optimize (about 20 to 49 people) |
| 481 | More members are quitting since spring, how do I find the cause? | `hormozi-scale` | `parts/stage-6-optimize.md` | Customer service: find out exactly who is leaving |
| 482 | Someone quit yesterday, how do I make sure they're locked out of everything? | `hormozi-scale` | `parts/stage-6-optimize.md` | IT: control who can get into what |
| 483 | The regional manager I want is happily employed elsewhere | `hormozi-scale` | `parts/stage-6-optimize.md` | Recruiting: go and get people who are not looking |
| 484 | Senior candidates turn us down because we have no health cover | `hormozi-scale` | `parts/stage-6-optimize.md` | HR: benefits and leader pay |
| 485 | Money keeps going out and I can't tell which team is worth it | `hormozi-scale` | `parts/stage-6-optimize.md` | Finance: see the return on each part |
| 486 | We hit 80 staff and half of them don't know what systems we use | `hormozi-scale` | `parts/stage-7-categorize.md` | Stage 7: Categorize (about 50 to 99 people) |
| 487 | Where do I find the cash to try a new ad platform? | `hormozi-scale` | `parts/stage-7-categorize.md` | Marketing: pay for a second channel before starting it |
| 488 | My service team only ever reacts to complaints | `hormozi-scale` | `parts/stage-7-categorize.md` | Customer service: from putting out fires to a planned path |
| 489 | I've lost track of who is at which interview | `hormozi-scale` | `parts/stage-7-categorize.md` | Recruiting: one pipeline for candidates |
| 490 | My managers message me every time they need to buy something | `hormozi-scale` | `parts/stage-7-categorize.md` | Finance: rules for spending without asking |
| 491 | We're at 180 staff and nobody is really excellent at anything | `hormozi-scale` | `parts/stage-8-specialize.md` | Stage 8: Specialize (about 100 to 249 people) |
| 492 | People who buy both our services get onboarded twice and it annoys them | `hormozi-scale` | `parts/stage-8-specialize.md` | Customer service: untangle the customer paths |
| 493 | We coded a scheduling app for our own crews and rivals want to pay for it | `hormozi-scale` | `parts/stage-8-specialize.md` | IT: tools and tech help by department |
| 494 | Four recruiters, four different ideas of a good candidate | `hormozi-scale` | `parts/stage-8-specialize.md` | Recruiting: one hiring standard |
| 495 | Nobody has checked what software we pay for in years | `hormozi-scale` | `parts/stage-8-specialize.md` | Finance: stop overpaying, guard the cash |
| 496 | 280 people, our flagship has stopped growing, where do we put our money next? | `hormozi-scale` | `parts/stage-9-capitalize.md` | Product: leave the earner alone and pick the next one |
| 497 | We need a mobile product, do we acquire a small firm or make our own? | `hormozi-scale` | `parts/stage-9-capitalize.md` | Buy it or build it |
| 498 | Map out the roles we'll need by the end of next year | `hormozi-scale` | `parts/stage-9-capitalize.md` | HR: the 12 to 18 month people plan |
| 499 | I don't want to sell, but I want the books clean enough that someone could buy us | `hormozi-scale` | `parts/stage-9-capitalize.md` | Finance: get sale-ready, even if you keep it |
| 500 | I work nine to five, so a hundred messages a day is impossible for me | `hormozi-scale` | `parts/scale-leads.md` | When the full 100 does not fit |
| 501 | I'm a physiotherapist, can I give patients a reward for sending friends? | `hormozi-scale` | `parts/lead-getters.md` | Check the field before offering any reward |
| 502 | The marketing firm set up the ad account under their own login | `hormozi-scale` | `parts/agencies.md` | Keep ownership in the user's name |
| 503 | Three of us bring in a few million a year, which phase does that make us? | `hormozi-scale` | `parts/stage-roadmap.md` | High sales, tiny team, or a crowd of freelancers |
| 504 | We went from twelve staff down to six after a bad year | `hormozi-scale` | `parts/stage-roadmap.md` | A team that shrank |
| 505 | My first hire starts Monday, what paperwork should be sorted? | `hormozi-scale` | `parts/stage-3-stabilize.md` | Before the first employee starts |
| 506 | A client on instalments skipped this month and went quiet | `hormozi-money` | `parts/downsells.md` | When a payment is missed |
| 507 | I have zero followers and no budget, how do I choose a title for my free guide? | `hormozi-leads` | `parts/lead-magnets.md` | No audience and no ad money? |
| 508 | Am I allowed to text business owners I have never spoken to? | `hormozi-leads` | `parts/cold-outreach.md` | Before the first cold message |
| 509 | This ad has only spent a few dollars, do I kill it yet? | `hormozi-leads` | `parts/ad-profit.md` | First check each ad had a fair run |
| 510 | Our 300-person firm is about to pour money into a new division, how do we decide when to pull out? | `hormozi-scale` | `parts/stage-9-capitalize.md` | Set the stop rule before the money moves |
| 511 | Two months of cash left and sales are flat, do I grind on? | `hormozi-founder` | `parts/push-or-pivot.md` | When the money is running out |
| 512 | A mentor programme wants eight thousand today and I would need to borrow it | `hormozi-founder` | `parts/skill-buying.md` | Before paying |
| 513 | I want to hire a closer but I cannot cover a wage | `hormozi-sales` | `parts/sales-pay.md` | Cannot afford a base yet? |
| 514 | A client cancelled halfway through the build and wants all their money back | `hormozi-money` | `parts/cancellations-and-complaints.md` | When a full refund does not fit cleanly |
| 515 | My worst performer just went on medical leave, can I end it now? | `hormozi-team` | `parts/hard-conversations.md` | Stop and get that advice first |
| 516 | I want software to reject weak CVs automatically | `hormozi-team` | `parts/ai-and-automation.md` | AI and people decisions |
| 517 | I think my own head is the thing capping my business | `hormozi-founder` | `parts/mindset-exercises.md` | Test the belief |
| 518 | Nobody from my background ever makes real money | `hormozi-founder` | `parts/mindset-exercises.md` | Test the belief |
| 519 | I keep polishing the product and never release it | `hormozi-founder` | `parts/mindset-exercises.md` | Test the belief |
| 520 | Part of me thinks I have no right to earn this much | `hormozi-founder` | `parts/skills-and-mindset.md` | Diagnose the owner |
| 521 | I never went to business school so I can't run a company | `hormozi-founder` | `parts/skills-and-mindset.md` | The "yet" swap |
| 522 | I second-guess every single thing I do | `hormozi-founder` | `parts/toughness-and-trade-offs.md` | The proof stack |
| 523 | I put off the important task every single day | `hormozi-founder` | `parts/lessons-ideas-and-pace.md` | The two fear questions |
| 524 | I've researched this choice for a month and still can't pick | `hormozi-founder` | `parts/decision-drills.md` | The undo-cost rule |
| 525 | I'm terrified this will blow up in my face | `hormozi-founder` | `parts/hard-seasons.md` | Spell out the downside |
| 526 | Everyone says a downturn is coming, do I pull back? | `hormozi-founder` | `parts/hard-seasons.md` | Hard times move share to those who stay |
| 527 | The buyer says her manager has the final say | `hormozi-sales` | `parts/objections-and-closes.md` | 3. Decision-maker |
| 528 | He was keen on the call and now he won't reply to anything | `hormozi-sales` | `parts/pipeline-and-follow-up.md` | The four-rung follow-up |
| 529 | She told me she's satisfied with her current supplier | `hormozi-leads` | `parts/first-customer-plays.md` | When they already have someone |
| 530 | Every new client hears about us from a friend, is that a problem? | `hormozi-scale` | `parts/lead-getters.md` | Why word of mouth is the one channel that compounds |
| 531 | Half my customers are weeks overdue on what they owe | `hormozi-scale` | `parts/stage-3-stabilize.md` | Money in, money out |

## Tricky ones (two skills could claim it)

When a phrase fits two skills, the order is offers, leads, sales, money, scale, team, founder.

| # | The user says | Should land on | Why |
|---|---|---|---|
| A | My ads get clicks but nobody buys | `hormozi-offers` first | Clicks with no sales usually means the offer, not the ad |
| B | Should I discount to get more customers? | `hormozi-money` (attraction offers) | A front-end discount is an attraction offer question. Discounting the core price is `hormozi-offers` |
| C | Should I offer a free trial? | `hormozi-money` | Trials live with front-end offers and downsells |
| D | Customers keep cancelling | `hormozi-money` (retention) | Keeping customers lives in the retention part. If they also never refer, `hormozi-scale` (referrals) is next |
| E | Should I offer a guarantee on my subscription? | `hormozi-offers` | Guarantees live in offers, whatever the product |
| F | They said it's too expensive | `hormozi-sales` (objections) | What to say live is sales. What cheaper option to build is `hormozi-money` (downsells) |
| G | Should I hire a salesperson? | `hormozi-sales` (sales team) | Sales hires live with the sales team part. Any other hire is `hormozi-team` |
| H | I want to start a second business | `hormozi-mentor` first | The mentor checks whether it is an escape, then hands to `hormozi-founder` |
| I | How do I raise my prices? | `hormozi-offers` (price changes) | Price lives in offers, even for subscriptions |
| J | I want to sell my company | `hormozi-founder` (selling a business) | The sale itself is founder. Making it run without you first is `hormozi-team` (owner role) |
| K | Customers keep cancelling, what should my staff do each week? | `hormozi-money` (retention habits) | The routines live in money. Paying staff for it is `hormozi-team` |
| L | Should I open a second location? | `hormozi-scale` (scale a service) | Prove one location first. Starting a different business is `hormozi-founder` |
