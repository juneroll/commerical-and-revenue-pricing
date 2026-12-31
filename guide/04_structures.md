# 4. Price structures and the price waterfall

**Why this chapter matters.** Companies rarely have one price. They have a list price, plus a tangle of versions, volume discounts, promotions and side deals. Much of the money a pricing team finds is hiding in that tangle, and it is the kind of work interns are often given.

## Versions: good, better, best

Offering three versions lets customers sort themselves by what they are willing to pay. The top version does two jobs. A few people buy it, and it makes the middle one look sensible.

When you design versions, change the things some customers care about a lot and others do not care about at all. If every customer needs a feature, it belongs in every version.

## Volume discounts

Buyers of large quantities usually cost less to serve and have more power to bargain, so they pay less per unit. You can see it in real receipts. This is one product, a hanging candle holder, from the UK online shop in your database:

| Quantity on the line | Average price paid | Compared with the smallest orders |
|---|---|---|
| 1 to 5 | £3.36 | |
| 6 to 11 | £3.00 | 10% less |
| 12 to 31 | £2.98 | 11% less |
| 32 to 63 | £2.55 | 24% less |
| 64 or more | £2.69 | 20% less |

Nobody published that price list. You will rebuild it yourself in SQL exercise 13. Notice the last row: the biggest orders pay *more* than the group before. Is that deliberate, or did somebody slip? A good analyst spots it and asks.

## Promotions: why the lift is not all profit

In your supermarket data, Minute Maid 64oz sells about 6.5 times as many cartons in weeks with an ad as in ordinary weeks. That looks like a triumph. Before you celebrate, subtract three things:

1. **Shoppers who would have bought anyway** now pay less.
2. **Shoppers who stocked up** will buy less in the next few weeks. You borrowed sales from the future.
3. **Shoppers who switched** from another product you also sell. You moved the sale; you did not make one.

What is left after those three is the **incremental** effect. Always ask for it.

## The price waterfall

This is the most useful picture in B2B pricing. It follows the money from the list price down to what the company keeps.

- **List price** is on the price sheet.
- **Invoice price** is what the bill says, after discounts.
- **Pocket price** is what stays after everything that never appears on the bill: rebates paid later, discounts for paying early, free freight.
- **Pocket margin** is the pocket price minus the cost of the product.

![Waterfall from a list price of 100 down to a pocket price of 79.8 and a pocket margin of 24.4](img/waterfall.svg)

*From the invented practice table `b2b_invoices`. Every number is a percent of list price.*

**Why it hides.** The invoice discount sits in the sales system, rebates in finance, and freight in logistics. Nobody sees the total. When McKinsey helped a lighting company add it all up and tighten its rules, average pocket price rose 3.6% in the first year and operating profit rose 51% ([McKinsey, 2003](https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/the-power-of-pricing)). Not every company has a leak that big, but it shows how much can sit unnoticed.

## Finding the leak fairly

Suppose one rep, Emery, gives 21.7% off on average and another, Avery, gives 12.1%. Is Emery careless?

Do not say so yet. Perhaps Emery has bigger customers who earn a bigger discount. **Compare like with like**: look at both reps on orders of the same size.

| Order size | Avery | Emery |
|---|---|---|
| 1 to 9 units | 3.8% | 12.4% |
| 10 to 19 units | 7.7% | 17.6% |
| 20 to 49 units | 12.0% | 21.2% |
| 50 or more units | 16.4% | 26.7% |

Now it holds up. Emery gives 9 to 10 points more at every size. Even so, open with a question and not an accusation: "Emery's discounts run about 9 points higher at every order size. Is there something about these customers I should know?" You may learn that Emery sells against a tough local rival, and you will still have a colleague afterwards.

## Self-test

1. List price is $80. The invoice discount is 15%. Then there is $3 of freight and a $2 rebate. What is the pocket price, in dollars and as a percent of list?
2. Why offer a "best" version that few people buy?
3. Give two reasons that a promotion can triple sales and still lose money.
4. A rep's average discount is twice the team's. What do you check first?

<details markdown="1"><summary>Check your answers</summary>

1. 80 x 0.85 = 68, minus 5 is **$63**, or 78.8% of list.
2. It makes the middle option look reasonable, and it catches the few who want more.
3. Any two: people who would have bought anyway paid less; people stocked up; people switched from another of your products; the margin was too thin to survive the cut.
4. Order size and customer type. Compare similar orders before you say anything.

</details>

**Now do:** Excel tasks 3 and 4, and SQL exercises 11 to 13.
