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
| 109 | They said it's too much, can I knock some off if they leave a review? | `hormozi-money` | `parts/upsells-downsells.md` | 4. Step-down ladder |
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
