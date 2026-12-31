# Exam 3 model answer

There is more than one good answer. This one would score well because it takes a position, shows the math, and admits what it does not know.

> **Recommendation: do not raise the everyday price by 5%. The gain is close to zero and we would lose about 7% of revenue.**
>
> - In ordinary weeks the product earns a 34.9% margin. After a 5% rise we can lose at most **12.5%** of volume before gross profit falls. That is a break-even elasticity of about **-2.5**.
> - My best estimate of the real elasticity is also about **-2.5** (-2.45 in ordinary weeks, -2.60 in all weeks with ads and deals held fixed). Volume would fall roughly 11 to 12%, and gross profit would move by about 1% either way.
> - Only 38% of units sell in ordinary weeks. Most shoppers buy on promotion, so an everyday price rise would miss them.
>
> **What could prove me wrong.** At -1.5 the rise earns about 6% more gross profit. At -3.6 it loses about 4%. These are 1990s prices, and I cannot see whether shoppers would switch to another juice we also sell.
>
> **Next step.** Look at promotions first, because that is where 62% of the volume is. If we still want to test the everyday price, it needs about half the chain: 40 stores with the new price, 40 without, for 8 weeks. A smaller test could not tell a good result from a bad one.

## The trap

If you plot ordinary weeks for all stores together, the elasticity looks like **-0.57** and the price rise looks brilliant. That number compares different stores with each other. Busy stores that charge more sell more anyway, which hides how shoppers in any one store react.

The fix is to compare each store with itself. In Python, add `C(store_id)`. In Excel, take the log of units and of price, subtract each store's own average with `AVERAGEIFS`, and run `SLOPE` on the results. The answer moves to -2.45.

## "Let's run a quick test" is not a full answer

Most people suggest a small test here. It sounds careful, but sales jump around from week to week, and a small test drowns in that noise. Using this chain's own history, this is how closely a test can measure the change in volume:

| Stores with the new price, and stores without | Weeks | Result is accurate to about |
|---|---|---|
| 8 and 8 | 8 | plus or minus 21 points |
| 20 and 20 | 12 | plus or minus 12 points |
| 40 and 40 | 8 | plus or minus 9 points |

We expect a fall of about 12% and break even at 12.5%. An eight-store test could report anything from -33% to +9% and teach us nothing. If you suggested a test, give yourself full marks for the next step only if you said how you would know it was big enough.

## Good answers to part C

1. "Fairly unsure. Two methods agree on about -2.5, but it comes from past price moves, not a test."
2. "Your instinct that it is premium is right: it earns our better margins. My worry is that we would give up 7% of revenue for about nothing in profit. Can I show you what the promotions are doing first?"
3. "Sales of the other juices on the shelf, so I can see switching. Competitor prices. Anything that changed in those stores in the same weeks."
4. "Tell her straight away, with the corrected number and what it changes. Then explain how I will stop it happening again."
