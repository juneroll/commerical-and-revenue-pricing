# 10. Measuring elasticity with Python

**Why this chapter matters.** Excel and SQL describe what happened. Python helps you work out *why*, by separating the effect of price from everything that moved with it. This is also what separates your portfolio from most others.

## If you have never written Python

Take the free [Kaggle Python course](https://www.kaggle.com/learn/python) and then [Pandas](https://www.kaggle.com/learn/pandas). You need five ideas for this chapter: variables, functions, lists, importing a library, and a pandas table. You do not need classes, loops inside loops, or machine learning.

## Warm up: functions 1 to 5

Open `exercises/python/pricing.py`. It has eight empty functions, each with an explanation and an example. The first five turn Chapters 2 to 4 into code:

1. `contribution_margin_pct`
2. `break_even_volume_change`
3. `midpoint_elasticity`
4. `best_price`
5. `pocket_price`

Fill in one, run `python check.py python`, and move to the next.

## The idea behind regression

You have thousands of store weeks, each with a price and a number of cartons sold. **Regression** draws the line that fits them best. The slope tells you how sales change as price changes.

One trick makes it a pricing tool. Take the logarithm of both price and units first. The slope then *is* the elasticity, because a small step in a logarithm is a percent change.

```python
import numpy as np
import statsmodels.formula.api as smf
from run import connect, query

df = query(connect(), "SELECT * FROM juice_sales WHERE product_id = 5")
fit = smf.ols("np.log(units) ~ np.log(price)", df).fit()
print(fit.params["np.log(price)"])      # -3.32
```

## Holding other things fixed

That -3.32 is too strong. In this store, price cuts and ads came together, and the regression cannot tell them apart unless you tell it about the ads:

```python
fit = smf.ols(
    "np.log(units) ~ np.log(price) + featured + on_deal + C(store_id)", df
).fit()
print(fit.params["np.log(price)"])      # -2.43
```

`featured` and `on_deal` say, "compare weeks with the same kind of promotion". `C(store_id)` says, "compare each store with itself, not with bigger or richer stores".

More than a quarter of what looked like price sensitivity was really the promotions. If you had planned a price cut on the first number, you would have been badly disappointed.

## How big can the store effect be?

Bigger than you would guess. For Florida's Natural in ordinary weeks, mixing 24 stores together gives an elasticity of **-0.57**, which says "raise the price, nobody minds". Comparing each store with itself gives **-2.45**. Same data, opposite advice. Any time your data mixes different places, customers or products, ask whether you are comparing like with like.

## From elasticity to a decision

Do not go straight from an elasticity to a "best price". The formula in function 4 assumes that customers react the same way at every price, which is only roughly true near prices you have already tried.

Try it on Minute Maid, with a unit cost of $1.58. At -2.43 the best price comes out at $2.68. At -1.19 it is $9.90, which is absurd for a carton of juice. The formula did not break. You asked it about prices nobody has ever seen.

Do this instead:

1. Work out the **break-even** for the change you are considering.
2. Get a **range** of estimates, not one.
3. If the whole range is on the same side of break-even, recommend it.
4. If the range crosses break-even, say so. Then test it, or find a better use of everyone's time.
5. Stay inside prices the data has actually seen.

## How big does a test need to be?

"Let's test it in a few stores" sounds careful, but it often teaches you nothing. Weekly sales jump around for many reasons, and a small test drowns in that noise. Using the history of this real supermarket chain, here is how closely a price test on Florida's Natural could measure the change in volume:

| Stores with the new price, and stores without | Weeks | Result is accurate to about |
|---|---|---|
| 8 and 8 | 8 | plus or minus 21 points |
| 20 and 20 | 12 | plus or minus 12 points |
| 40 and 40 | 8 | plus or minus 9 points |

If break-even is a 12% drop, the first test cannot tell success from failure. More stores help more than more weeks. Before you propose any test, ask what size of effect you need to see, and whether this test could see it.

## Finish the functions

6. `loglog_elasticity`: the first regression above
7. `controlled_elasticity`: the second
8. `rooms_to_protect`: Littlewood's rule from Chapter 5

## Self-test

1. Why take logarithms before running the regression?
2. What does `C(store_id)` do, in plain words?
3. Your range of estimates is -1.5 to -3.0, and break-even for the change is -2.2. What do you recommend?
4. Why is "the model says the best price is $9.90" a bad sentence?

<details markdown="1"><summary>Check your answers</summary>

1. So that the slope reads directly as an elasticity: percent change against percent change.
2. It compares each store with itself, so differences between stores cannot be mistaken for the effect of price.
3. Say that the evidence does not settle it. Recommend a test large enough to measure the difference, or a smaller change.
4. The model has never seen a price near that. It is guessing far outside its data.

</details>

**Now do:** functions 1 to 8, then **Exam 2**.
