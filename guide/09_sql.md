# 9. SQL: getting the data yourself

**Why this chapter matters.** Company sales data lives in databases, not spreadsheets. Without SQL you wait for somebody else to send you a file. With it you can answer your own questions, and ask better ones.

## Before you start

Do the free lessons at [SQLBolt](https://sqlbolt.com), at least 1 to 12. They run in your browser with nothing to install. SQLBolt does not cover window functions, which you need for exercises 9, 15 and 16. For those, take [Kaggle's Advanced SQL](https://www.kaggle.com/learn/advanced-sql), which is also free.

## How a query thinks

You write a query in one order, and the database works in another. Knowing the real order explains most beginner errors.

| Step | Part | What happens |
|---|---|---|
| 1 | `FROM`, `JOIN` | Collect the rows |
| 2 | `WHERE` | Throw out rows you do not want |
| 3 | `GROUP BY` | Put the rest into piles |
| 4 | `HAVING` | Throw out piles you do not want |
| 5 | `SELECT` | Work out the columns, including `SUM` and `AVG` |
| 6 | `ORDER BY`, `LIMIT` | Sort, and keep the top few |

This is why you cannot write `WHERE SUM(units) > 100`. At step 2 there are no piles to add up yet. Use `HAVING`.

## A worked example

**Question:** in which weeks did store 5 earn the most from Tropicana 64oz?

Start with the plainest version and look at it:

```sql
SELECT week, price, units
FROM juice_sales
WHERE store_id = 5 AND product_id = 4
LIMIT 5;
```

Then build it up one step at a time:

```sql
SELECT week, price, units,
       price * units AS revenue
FROM juice_sales
WHERE store_id = 5 AND product_id = 4
ORDER BY revenue DESC
LIMIT 5;
```

**Look before you trust.** After every query, ask three things. Is the number of rows about right? Is the total believable? If I pick one row and do it by hand, does it match?

## The mistake to avoid most

The simple average price of Minute Maid 64oz is $2.24. The average price people *paid* is $1.96. That is a 28-cent gap on one carton, and only the second number is what the business earned.

The simple average treats a slow week and a busy week the same. Because shoppers buy more when it is cheap, busy weeks are the cheap ones. So whenever you average a price, a margin or a rate, divide the totals:

```sql
SUM(price * units) / SUM(units)   -- right
AVG(price)                        -- usually wrong
```

You will meet this again in exercises 4, 5, 7 and 13. It is also a favorite interview trap.

## The 16 exercises

Each one is a file in `exercises/sql`. It holds the question, the columns to return, why it matters, and a hint. Write your query at the bottom, then:

```
python run.py exercises/sql/01_read_the_shelf.sql
python check.py sql 1
```

| | Exercise | New skill | Real question behind it |
|---|---|---|---|
| 1 | Read the shelf | `SELECT`, `ORDER BY` | What do we sell? |
| 2 | Find the deep discounts | `WHERE` | When did we go too low? |
| 3 | Total the till | `GROUP BY` | Which products matter? |
| 4 | Two kinds of average price | Weighted average | What did people really pay? |
| 5 | Profit by tier | `JOIN` | Is revenue hiding weak profit? |
| 6 | What an ad does to sales | `CASE` | How much of the lift is the ad? |
| 7 | Hotel scorecard | Mixed filters | How are we doing? |
| 8 | Price through the year | Dates | When is demand strong? |
| 9 | Who pays the bills | `SUM() OVER ()` | Whose prices are risky to touch? |
| 10 | Early bookers cancel more | Making groups | What is an early booking worth? |
| 11 | Clean the receipts | Data checking | Can I trust this data? |
| 12 | One product, many prices | `HAVING` | Is anyone in control? |
| 13 | The quantity discount | Rebuilding a price list | What are the unwritten rules? |
| 14 | Follow the money down | Waterfall | What do we really keep? |
| 15 | Rank the discounters | `RANK()` | Who is giving it away? |
| 16 | Before and after a price cut | `LAG()` | What happened when we changed the price? |

**When you are stuck:** wait ten minutes, then read the hint. Wait another twenty, then read the solution. Close it, and write the query again from memory. Copying a solution teaches you nothing; rebuilding one does.

**Say it out loud.** After each exercise, finish this sentence: "This tells the business that...". If you cannot, you have a number and not a finding.
