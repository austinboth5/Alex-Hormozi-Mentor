# Customer Numbers: Forecasts and Price Tests

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: his public YouTube videos on customer math, forecasting, and pricing tests (logged in `SOURCES.md`).

This part adds quick sums on top of `parts/money-model.md`, Part 1. Use it when the user wants to know where the business is heading, what a customer is worth with little history, who is worth paying more to win, or which of two prices earns more.

Use the user's real numbers. Use gross profit (what is left after the direct cost to deliver), not revenue. If a number is missing, say so and show how to find it.

## Where revenue is heading

A quick forecast of where the business settles if nothing changes.

```
settled monthly revenue       = new customers per month x lifetime revenue per customer
settled monthly gross profit  = new customers per month x lifetime gross profit per customer
settled customer count        = new customers per month / monthly churn
```

Churn is the share of customers who leave each month. The customer count sum is the same one as `parts/retention.md`, The growth ceiling. This section adds the money version and how to use it.

**How to read it**

- Today is below the settled number: the business grows toward it with no changes.
- Today is above it: the business is already shrinking toward it. Something broke. Either a source of customers was lost or, more often, delivery slipped as the business grew and more people now leave. Ask which.

**Use it for staffing.** Staffed for more customers than the settle point means cuts are coming unless sales or churn change. Staffed for fewer means hire and train before delivery cracks.

**Smooth it.** Small firms jump around month to month. Work the sum on the last 3, 6, and 12 months and compare the three answers. If the 3-month answer is well below the 12-month one, the trend is down.

Example: 10 new customers a month, each worth 2,400 in lifetime revenue, settles at 24,000 a month. A business doing 35,000 today on those numbers is heading down.

For one-time sales with no repeat buying there is no churn to use, so the settled figure is simply sales per month times profit per sale. This assumes the pace of sales, churn, and price all hold. It shows a direction. It is not a promise.

## Quick lifetime figures

Two shortcuts for what a customer is worth. The fuller method is in `parts/lifetime-value.md`, Lifetime gross profit from your records.

- **New business, little history.** Count customers at the start of last month. Count how many of those were still there 30 days later. Nine of ten staying means about 10% leave a month, so the average stay is roughly ten months. Multiply by monthly gross profit per customer. Treat it as a first guess and redo it each month. If nobody has left yet, the sum breaks (it says they stay forever). Count only the months customers have actually stayed so far.
- **Established business.** Last year's total gross profit divided by the number of customers served. This comes out low for repeat buyers, which is the safe direction.

**In a service, delivery cost includes the pay of the people doing the work and any money passed through** to others, such as ad spend bought for a client. A service can look like five to one on revenue and make nothing once those are counted.

**"Is that a good cost per lead?" has no answer alone.** Work back: gross profit per customer, times the share of leads who buy, gives what one lead is worth. That is the break-even point, not the target. Example: 900 of gross profit and one lead in twenty buying makes a lead worth 45. At three to one, the full cost per lead, with selling time counted, should be 15 or less.

## Where to start fixing

Work the two sides of the ratio from opposite ends.

- **Customer worth: build from the back.** Start with the most valuable thing a customer could ever buy from the user, then work backwards to what leads into it.
- **Cost to win a customer: fix from the front.** Start with the ad, the offer, and the headline. Early steps touch the most people, so they have the most room.
- **Exception:** if one later step is far below normal (for example, almost nobody who books shows up), fix that first.

**Work filter.** Ask of any task: does it win customers for less, or make each one worth more? If neither, question why it is on the list.

## Cost of a permanent customer

A permanent customer is one who in practice never leaves. For a business where people come and go quickly, use "stays two years or more".

```
cost of a permanent customer = cost to get a customer / share of new customers who become permanent
```

1. Ask: "Of the customers who joined two years ago, how many still buy?" That share is the hit rate.
2. Work the sum for each source of customers or each type of buyer.
3. Study what the permanent ones have in common: who they are, where they came from, what they bought first.
4. Aim marketing at people like them, even when each one costs more to win.

Example: source A costs 100 per customer and one in ten stays. That is 1,000 per permanent customer. Source B costs 200 and one in three stays. That is 600. The dearer source is the cheaper one.

This works for subscriptions and for habit buying with no contract, such as a daily coffee. A small business may have too few long-stayers to show a pattern. Say so, and treat any pattern from a handful of people as a guess to test.

## Compare prices by money per visitor

For a subscription, the best price is not the highest one. It is the one that earns the most per person who sees the offer.

```
subscriber worth    = monthly gross profit per subscriber / monthly churn
money per visitor   = subscriber worth x share of visitors who buy
```

To compare two prices, divide one subscriber worth by the other. The answer is how much better the weaker one has to convert to draw level.

Made-up example, using price for simplicity: 60 a month with a quarter leaving each month is worth 240. 100 a month with half leaving is worth 200. The lower price wins before conversion is even counted. 240 divided by 200 is 1.2, so the higher price would need 1.2 times as many buyers per visitor just to draw level.

- **Hidden numbers.** If the billing dashboard does not show this, open the record of each cancelled member, note the total they paid, and average them.
- **Sensitivity differs by price level.** In his experience, changing a low price that people buy alone on a page moves conversion a lot. Changing a high price sold by a person in conversation moves it little across a wide range.
- **Nobody outside can say what to charge.** Pick a starting price, measure, move it, measure again. Review the price on a schedule. The simplest fair test shows everyone one price for a set time, then the other. Honour any price a buyer was shown, and never set a price by a personal trait. With few visitors, a small difference is probably chance.

Before changing a price, also run `parts/money-model.md`, Check a price change first. Churn benchmarks he quotes come from one platform's paid groups, so do not use them as a target for other fields.

## When two prices earn the same

His view changed over time. Tell the user both, and which one fits them.

- **Earlier view:** charge well above the market and raise the price first. This is still what `hormozi-offers` teaches for a core offer with strong value behind it.
- **Later view, mainly for recurring products:** price so the customer feels they get far more than they pay for, because that is what makes people stay and tell others. When a test shows two prices bringing in about the same total, pick the lower one, as long as the margin stays healthy. Compare total gross profit, not revenue.

Why the lower one: the same money comes from more customers. More customers means more people to keep, more people to offer the next thing to, and more people talking. This suits products and groups that cost little to deliver to one more person. For a one-person service, more customers for the same money is only more work, so take the higher price. His example: he tested an add-on at several prices and the totals came out about the same. In hindsight he says he would have priced a yearly program lower and worked on renewals, instead of a higher price that most buyers paid once.

**The fear of annoying people who joined at the higher price.** The worst case is that they cancel and rejoin at the lower one. The fairer route is to move them to the new price and tell them.

Ask the user: "At which price do the most customers still pay a year later?"

Keep the margin floor from `parts/money-model.md`, Margin for a service business. A lower price that breaks the margin is not this lesson.

## What to hand back

1. The settled revenue, gross profit, and customer count, on 3, 6, and 12 months, with a one-line reading.
2. A lifetime gross profit figure and which shortcut produced it.
3. What one lead is worth, when the user asked about lead cost.
4. Cost of a permanent customer by source, and the traits the long-stayers share.
5. For a price question: subscriber worth and money per visitor at each price, the test to run, and how long to run it.
6. One action for today and the number that will show it worked.

## Mistakes to call out

- Reading today's revenue as the future when the settled number is lower.
- Hiring for a size the numbers will not hold.
- Forecasting from one good month.
- Judging a lead cost without knowing what a customer is worth.
- Leaving delivery staff pay or pass-through spend out of delivery cost.
- Chasing the cheapest leads when they do not stay.
- Picking the highest price without checking who still pays later.
- Lowering a price below the margin floor.
- Treating a pattern in five customers as proof.

## Guardrails

Every sum here assumes steady conditions, so present results as estimates. Prices shown to buyers must be real and clearly stated. If the price changes for current customers, give notice and follow the agreement they signed. Renewal and price-change rules differ by place, so check local law. Figures from Hormozi's own companies are his history, not typical results. This is not accounting, tax, legal, or financial advice.
