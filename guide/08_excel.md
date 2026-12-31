# 8. Excel: the everyday tool

**Why this chapter matters.** Excel is the skill nearly every job ad names, and interviews test it directly. Candidates for pricing jobs at Revenue Management Labs and Hertz describe live Excel tests, with tasks such as removing duplicates, summing with conditions and looking up values with a formula ([Glassdoor](https://www.glassdoor.com/Interview/Revenue-Management-Labs-Interview-Questions-E2878908.htm), [Glassdoor](https://www.glassdoor.com/Interview/Hertz-Revenue-Management-Analyst-Interview-Questions-EI_IE4071.0,5_KO6,32.htm)). Google Sheets works for everything in this chapter.

## The ten things to know

| Skill | What it is for |
|---|---|
| Fixed references, `$B$2` | Pointing many formulas at one input |
| Tables (Ctrl+T) | Formulas that grow with your data |
| Pivot tables | Totals by group, in seconds |
| `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` | Totals with conditions |
| `XLOOKUP`, or `INDEX` and `MATCH` | Bringing in a column from another table |
| `IF` and `IFERROR` | Rules, and tidy handling of gaps |
| `SUMPRODUCT` | Weighted averages in one cell |
| Data tables (What-If Analysis) | Testing many scenarios at once |
| Remove duplicates, filters | Cleaning |
| `SLOPE`, `LN` | A quick elasticity estimate |

## Three habits that make people trust your work

1. **Put inputs in one place** and color them. Never type a number inside a formula. When someone asks "what if cost goes up?", you change one cell.
2. **Add a check row.** Do the parts add up to the total?
3. **Keep the raw data on its own sheet** and never edit it.

## The four tasks

Run `python scripts/make_excel_pack.py` first. It creates a folder called `excel_pack` with the files you need. Type your answers into `exercises/excel/my_answers.json`, then run `python check.py excel`. The answers are plain numbers, with no currency or percent signs.

### Task 1. Build a price and profit model

**Why:** this small model sits behind most pricing decisions.

Start from a blank sheet. Inputs: price $4.00, unit cost $2.60, volume 10,000 units, fixed cost $8,000.

- **1a.** Contribution margin, in percent.
- **1b.** Profit.
- **1c.** You cut the price by 10%. By what percent must volume rise to keep the same profit?
- **1d.** You cut the price by 10% and elasticity is -2, so volume rises by 20%. What is the profit?

### Task 2. Build a scenario grid

**Why:** you rarely know the elasticity. A grid shows which decisions are safe across a range of guesses.

Extend Task 1. Put price changes of -10%, -5%, 0%, 5% and 10% down the side. Put elasticities of -1, -1.5, -2 and -3 across the top. Volume change is elasticity times price change. Fill the grid with profit, using a data table or fixed references.

- **2a.** Profit at +5% and elasticity -1.5.
- **2b.** Profit at +10% and elasticity -3.
- **2c.** How many of the 20 cells beat today's profit?

Now look at the pattern, not just the numbers. Where does a price rise stop being a good idea? That edge is what you would discuss with a manager.

### Task 3. Pivot real sales

**Why:** you will do this in your first week.

Open `excel_pack/juice_store_5.csv`, which is one real supermarket. Add a revenue column, then build a pivot table by product.

- **3a.** Total revenue for the store.
- **3b.** Average price *paid* for product 5: revenue divided by units, not the average of the price column.

### Task 4. Join two tables

**Why:** the facts you need are always in another file.

Use `XLOOKUP` to bring `size_oz` and `tier` in from `juice_products.csv`. Then work out ounces sold (units times size).

- **4a.** Average price paid per ounce for the premium tier, in **cents**.
- **4b.** The same for the store brand, in **cents**.
- **4c.** Gross margin for the premium tier, in percent. Gross profit on each row is revenue times `margin_pct` divided by 100. Total it, then divide. Do not average the percentages.

**Practice for speed.** Once all 12 answers are right, delete your file and do it again. Then once more a week later, against a 45-minute timer. Interviews are timed, so being right slowly is only halfway there.
