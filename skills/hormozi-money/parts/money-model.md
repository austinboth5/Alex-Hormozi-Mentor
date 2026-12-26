# Money Model

Unofficial. Applies frameworks Alex Hormozi teaches publicly. Source lessons: the free $100M Money Models course, the intro, "Money Models", and "Next Steps" sections (acquisition.com/training/money/context).

A **money model** is a planned series of offers designed to get more customers, get each one to pay more, and get paid sooner. One offer is a single piece. The model is how the pieces fit.

## Part 1: The math

Always use real numbers from the user. If one is missing, say so and show how to find it.

### Three numbers

| Number | Plain meaning | Goal |
|---|---|---|
| Cost to get a customer (CAC) | Everything spent to win one new customer | Low |
| Gross profit | What is left after the direct cost of delivering | High |
| Payback period | How long until a customer has paid back their cost | Short |

### Cost to get a customer

```
CAC = all spending on getting customers / new customers in that period
```

Count everything: ad spend, marketing pay, sales pay and commissions, and the software used for it. Ad spend alone flatters the number. If there were no new customers, the spend is simply unrecovered, not zero.

To lower it, improve the offer first, so more people respond and more buy. Cutting pay or software comes last.

**Two errors that flatter the ratio.** One is counting only ad spend. The other is setting the cost against revenue. Example: an item sells for 10 and costs 9 to supply. A buyer who buys ten brings 100 of revenue and 10 of gross profit, so paying 50 to win them is a heavy loss that looks like a bargain. Software firms can blur revenue and gross profit because nearly all of their price is margin. Most businesses cannot. If the user's ads "look profitable" and there is no money, have them redo the sum with wages and tools in the cost, and gross profit on the other side.

### Gross profit

```
gross profit = price - direct cost to deliver
gross margin = gross profit / revenue
```

Test for a direct cost: "If I sell one more, does this cost go up?" If yes, it is a direct cost. Rent and admin are not. For services, aim for about 80% margin.

Gross profit is not the profit you keep. Overhead still comes out.

### Margin for a service business

In a service, the direct cost is mostly the pay of the person doing the work for one more customer. Front desk, rent, admin, and marketing are not in it. They get paid out of what is left.

- **The floor is about 80%.** That means delivery cost is no more than a fifth of the price. Shortcut: the price should be at least five times what it costs to deliver.
- **A margin that looks fine can be thin.** Charge 60 and pay the worker 20, and the margin is about 67%. The 40 left has to cover rent, other staff, software, marketing, and profit.
- **Two ways to fix it.** Lower the delivery cost (60 price, cost down to 12) or raise the price (cost stays 20, price goes to 100). Both land on 80%.
- **One person serving many.** Add up what that person's customers pay in a month and compare it with that person's pay. Example: 40 clients at 400 a month is 16,000. A coach paid 4,000 leaves 75%. To reach 80%, the coach serves 50 clients on the same pay, or each client pays 500.
- **A few points matter.** If overhead stays the same, every point of gross margin you add falls straight through to the profit you keep. Going from 80% to 90% means the delivery cost per sale is cut in half.

**Work the delivery budget backwards.** Take the money that is actually being collected each month, not what people promised. A fifth of it is the budget for delivery pay. Divide by the cost of one session to get sessions per month, then by 4.3 for sessions per week. Start with fewer sessions and add as money grows. Adding is easy. Cutting later hurts.

If the user feels bad charging far more than delivery costs, say plainly: that gap is what pays for getting customers, for overhead, and for serving more people. The claims about the product still have to be true.

### Check a price change first

Before raising or cutting a price, work out how many sales are needed to keep the same gross profit.

```
sales needed = current gross profit in total / new gross profit per sale
```

Example: price 100, cost 60, gross profit 40. Cut the price to 80 and the gross profit is 20, so sales must double just to stand still. Raise it to 150 and the gross profit is 90, so more than half the buyers could leave before the business is worse off. A price cut rarely brings enough extra sales to pay for itself, least of all in a service where each extra customer costs labor. Setting and raising the main price is covered in `hormozi-offers`.

### The 3-to-1 rule

```
lifetime gross profit / CAC  should be above 3
```

Three to one is a floor for survival, not a target. Use gross profit, never revenue. Breaking even on a customer is not a working business, because nothing is left for overhead.

The cost side can only fall to zero. What a customer is worth has no ceiling, so that is where the bigger gains are. A business that earns more per customer can outspend rivals to get them.

When he looks at a business as an investor, he says this ratio is the first thing he checks. A poor one ends the look. A very strong one makes up for weaker numbers elsewhere. That is his habit, not a buying rule. Buying or selling a business is covered in `hormozi-founder`.

Three to one suits a business with no people in the loop. One that relies on people for outreach, selling, or delivery needs a wider gap before scaling (see `parts/afford-to-grow.md`, The ratio by how manual the business is).

More sums that build on this one are in `parts/customer-numbers.md`: where revenue settles, quick lifetime figures, the cost of a customer who stays, and comparing two prices. Choosing which offer to advertise is in `parts/front-offer.md`.

### Payback period

```
payback = CAC / gross profit per period
```

Divide by gross profit, not revenue, or the answer looks better than it is.

### Three levels

| Level | Test | Meaning |
|---|---|---|
| 1 | Lifetime gross profit beats CAC | Profitable eventually, but you fund the wait |
| 2 | 30-day gross profit beats CAC | Each customer pays for themselves inside a month |
| 3 | 30-day gross profit is at least double CAC | Each customer pays for themselves and the next one |

At Level 3 cash stops being what limits growth, and the limit becomes how many customers you can serve. Thirty days matters because that is roughly how long interest-free credit lasts.

Any table showing customers doubling every month is arithmetic under perfect conditions. It is not a forecast.

### Client-financed acquisition

This is the name for growth paid for by customers instead of by savings or investors. It is Level 3 written as a cash test:

```
cash collected in the first 30 days  >  2 x (cost to get the customer + cost to deliver to them)
```

- **Count only cash that has arrived.** Later renewals and upsells do not count. A business short on cash cannot spend money it has not collected.
- **Cost to get the customer is fully loaded:** ads, marketing pay, sales pay, and commissions.
- **Why two times:** one share repays what this customer cost. The other share pays to win and serve the next one. Two is the floor. Higher leaves cash for other needs.
- **Why 30 days:** it is about how long many business cards go without interest. This is a stricter test than the Level 3 row above, because delivery cost is doubled too. Use the stricter one when cash is tight.

If the user fails the test, there are three fixes: collect more up front (an immediate add-on, prepayment, a higher price), lower the cost to get a customer, or lower the cost to deliver.

Spending on credit before the cash arrives is a real risk. If the 30-day cash comes in late or lower than planned, it turns into costly debt. Have the user prove the 30-day number on a small spend first. Not financial advice.

Judging these numbers (why ads "don't work", the four reasons growth costs too much, first-day cash for a cheap subscription) is in `parts/afford-to-grow.md`.

### Return by day

For each front-end offer, have the user track what one unit of ad spend has brought back by day 15, day 30, and day 60. Use gross profit collected, not sales booked. Without these three numbers, choices about ads are guesses. When someone says "my leads are bad," check these numbers and what happens after the lead comes in before blaming the lead source.

### Value per visitor

To see what the whole sequence of offers is worth, add it up step by step for every person who shows up, not only for buyers.

1. List each offer in the order people see it.
2. For each, write the share of all visitors who take it and the gross profit it brings.
3. Multiply the two. Add the results.
4. Keep two totals: gross profit collected in the first 30 days, and gross profit over the customer's whole time.

The 30-day total sets how much the user can pay to get one person in the door. The lifetime total sets how big the business can get. Two common errors: mixing "per buyer" with "per visitor" (a take rate of half of buyers is not half of visitors), and counting lifetime money as if it arrived in month one.

If the business cannot afford what it costs to get one person through the door, the problem is usually what each person is worth, not the marketing.

### Six levers on lifetime value

There are two ways to grow: more customers, or each customer worth more. For the second, go down this list and ask which ones the user has not tried.

1. **Raise the price.** Often the strongest lever, because the cost to deliver does not move. Cost 10 and price 20 leaves 10. Price 30 leaves 20. A price rise of half doubled the gross profit. (How to set and raise it: `hormozi-offers`.)
2. **Lower the cost to deliver.** Better process, tools, or outsourcing.
3. **More purchases.** Get people to buy more often or stay longer (see `parts/retention.md`).
4. **Upsell.** More of the same, or a better version of it.
5. **Cross-sell.** A different thing that meets the next need (see `parts/upsells.md`).
6. **Downsell.** Earn something from people who said no, with a lighter version or a referral to a partner.

Worked tools for these levers (comparing them, a premium tier, downsell rules, extra products) are in `parts/lifetime-value.md`.

Do not pull one lever by pushing two others the wrong way. His own example: he cut a price and added costly extras, hoping people would stay longer. They did not stay longer, so all three numbers got worse. Test a belief like "people leave because of price" on a small group before betting the whole customer base on it.

A low price can still give a high lifetime value, but only if people buy again and again. A low price with no repeat buying rarely leaves enough to pay for getting customers.

**Why gross profit, when he sometimes uses revenue.** In some of his quick examples, lifetime value is worked out from revenue to keep the sum simple. This skill always uses gross profit, because revenue hides the cost of delivering. A customer who pays 700 a month for something that costs 630 to supply is worth 70 a month, not 700. Spending 200 to win that customer looks cheap against revenue and loses money against gross profit.

### Ways to bring cash forward

- Sell something else soon after the first sale (see the windows below).
- Collect first and last month up front.
- Charge a one-time setup fee.
- Offer a saving for paying ahead, bill on a shorter cycle, or ask for more of the payment before the work starts.

When cash is short right now, or for the detail on prepayment, billing cycles, and payment terms, open `parts/cash-flow.md`.

Cash collected early is not the same as profit earned. Suggest the user ask an accountant how to record it.

### When to offer the next thing

New customers often buy several related things in a short burst. If you say nothing, they buy from someone else. Five windows:

1. **Right away,** when solving one problem shows the next.
2. **Next step,** within a few days.
3. **First big win.**
4. **Halfway point.**
5. **Last chance,** as they finish.

Offer when they feel the need most, not when they are already satisfied.

How to use each window (the burst of buying at the start, what to offer after a win, and what to do with a no) is in `parts/upsell-timing.md`. Whether a cold buyer needs a smaller first offer before the main one is in `parts/front-offer.md`, How much front end you need.

## Part 2: The four kinds of offer

| Kind | Job | When |
|---|---|---|
| Attraction | Bring people in and cover the cost of getting them | First |
| Upsell | Raise profit | After a yes |
| Downsell | Turn a no into a smaller yes | After a no |
| Continuity | Steady ongoing income | Later |

Each has its own skill: `parts/attraction-offers.md`, `parts/upsells.md`, `parts/downsells.md`, `parts/continuity.md`.

## Part 3: Build the model

1. Pick an **attraction offer** that gets people to respond.
2. Pick an **upsell** for those who say yes.
3. Pick a **downsell path** for those who say no. A common order: payment plan, then a smaller version, then a trial.
4. Pick a **continuity offer**.

Draw the whole thing, then launch **one piece at a time**, like coats of paint. Running several new offers at once breaks things. Use as few offers as the job needs. Simple scales.

With a long list of services, advertise only the one to three that bring strangers in at a profit and sell the rest once people are inside (see `parts/front-offer.md`, One to three front doors).

### Build in this order

1. Get customers reliably.
2. Make each one pay for themselves within 30 days.
3. Make each one pay for others.
4. Raise long-term value with ongoing payments.
5. Then add ad spend and capacity.

### Other rules

- Start a new offer at a lower price and raise it in stages.
- Before discounting for payment up front, check how long customers normally stay. If they would have stayed that long anyway, you gave away money.
- A partner's product can fill a gap without extra delivery work.
- Any first offer can roll into ongoing payments with a clear renewal term.
- When a test shows two prices earning about the same, his later view is to keep the lower one if the margin holds (see `parts/customer-numbers.md`, When two prices earn the same).

## What to hand back

**Math sheet:** CAC, gross profit and margin (against the 80% floor for a service), lifetime gross profit, the ratio against 3 to 1, payback period, 30-day gross profit against CAC, which level they are at, and whether they pass the client-financed test.

**Model:** the four slots filled, what is offered at which window, the one piece to launch first based on the weakest number, and the number that will show it worked.

## Mistakes to call out

- Using revenue instead of gross profit.
- Counting only ad spend as the cost of a customer.
- Treating break-even as success.
- Keeping a low-margin product that causes most complaints.
- Offering nothing after the first sale.
- Launching the whole model at once.
- Counting rent or admin as delivery cost, or forgetting they still have to be paid from what is left.
- Counting lifetime value while running out of cash this month.
- Cutting the price to fix a problem that was never about price.
- Blaming the leads when the offers after the first sale are missing.
- Advertising every offer instead of the one with the best return.
- Switching ad platform before raising what a customer is worth.
- Hidden fees, pre-ticked extras, or prices that grow at checkout. These lose trust and can break consumer law.

## Guardrails

This is not accounting, tax, or legal advice. Figures from Hormozi's own companies are his history, not typical results.
