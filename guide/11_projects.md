# 11. Four projects for your portfolio

**Why this chapter matters.** A project answers the question every interviewer is really asking: can this person do the work? Someone who interviewed for a pricing role at Wayfair described an hour-long call about a quantitative project they had done, with plenty of follow-up questions on what they would change and what went wrong ([Glassdoor](https://www.glassdoor.com/Interview/Wayfair-Pricing-Analyst-Interview-Questions-EI_IE134525.0,7_KO8,23.htm)). One project you know inside out beats five you half remember.

## How to do each one

1. Copy `projects/_template` and rename it, for example `projects/01-discount-leak`.
2. Write the question at the top before you touch the data.
3. Do the analysis, saving your SQL and Python in the folder.
4. Write the README last. Put the answer in the first line.
5. Make one chart that proves the point. One.
6. Commit and push.
7. Explain it to someone who does not work with data, in three minutes. Fix whatever confused them.

Every README should pass this test: can a stranger read the first two lines and know what you recommend?

## Project 1: Find the discount leak

**The question.** A manufacturer has 2,400 invoices. Where is it losing money between list price and pocket price, and what should it do first?

**Why this one.** It needs only SQL and Excel, and it is close to what an industrial pricing intern is asked to do.

**Data.** `b2b_invoices`. It is invented, and your README must say so.

**Steps**

1. Build the waterfall for the whole company, in percent and in dollars.
2. Split it by product line, region and sales rep.
3. Find the rep who stands out. Then compare reps **within the same order size** (1 to 9, 10 to 19, 20 to 49, 50 or more).
4. Work out what the gap is worth in dollars.
5. Recommend one change, and say who might object and why.

**Check yourself.** List revenue is $9,493,888 and the pocket price is 79.8% of it. If Emery had discounted like the other reps at each order size, the company would have kept about $89,400 more.

**Common mistake.** Averaging each invoice's discount percent, so that a $36 order counts as much as a $60,000 one. Weight by revenue.

## Project 2: Recommend a price

**The question.** Pick one juice product. Should the chain raise its everyday price by 5%, hold it, or cut it?

**Why this one.** It covers the whole job: real data, a messy answer, and a recommendation you must defend.

**Data.** `juice_sales`, `juice_products` and `juice_stores`. Do not use product 3; it is in Exam 3.

**Steps**

1. Describe the product: price paid, margin, units, and the share sold on promotion.
2. Work out break-even for a 5% rise and a 5% cut.
3. Estimate elasticity at least three ways: price only, with controls, and ordinary weeks only.
4. Put the estimates and the break-even line on one chart. That is your chart.
5. Recommend something. Then write the strongest argument against yourself.

**Check yourself.** For Dominick's 64oz (product 10) the margin is 23.8%, so a 5% rise breaks even at an elasticity of about -3.5. The controlled elasticity is -2.81.

**To go further.** Split stores into three groups by income. Are shoppers in poorer areas more sensitive to price? In this data they are, for 10 of the 11 products. Then write a paragraph on whether you would charge different prices, using the three checks in Chapter 6.

**Common mistake.** Reporting one elasticity to three decimals as if it were a fact.

## Project 3: Should the hotel take the group?

**The question.** A tour company wants 30 rooms at the Resort Hotel for seven nights at €125 a night. Should the hotel accept for August 8 to 14, 2016? What about January 11 to 17, 2016?

**Why this one.** Revenue managers make this call every week. It is called displacement analysis: what would the group push out?

**Data.** `hotel_bookings`. Use `projects/nightly_rooms.sql` to count the rooms sold each night. The hotel's size was never published, so assume 187 rooms, the most ever sold in one night. Say in your README that this is an assumption.

**Steps**

1. For each night, work out how many rooms were free.
2. Work out how many regular guests the group would push out, and what they would have paid.
3. Compare that with what the group would pay.
4. Do the same for January. What is the lowest rate you would accept then?
5. Add the risk: 61% of group bookings in this data were canceled. What terms would you ask for?

**Check yourself.** In August the group brings in €26,250 but pushes out about 177 room nights worth roughly €33,500, so you would lose about €7,200. In January it pushes out nobody.

**Common mistake.** Comparing €125 with the average rate for the year. Only the nights in question matter.

## Project 4: Your own industry

**The question.** Choose it yourself, in the industry you want to work in.

**Why this one.** It shows real interest, and it gives you something to say when they ask, "Why us?"

**Where to find data**

- [Inside Airbnb](https://insideairbnb.com/get-the-data/): listings and prices in many cities. Free to use if you credit them (CC BY 4.0)
- The other product categories in the [Dominick's data](https://www.chicagobooth.edu/research/kilts/research-data/dominicks), from cereal to shampoo (academic use only)
- Your own: write down 20 prices every day for three weeks. Flights to one city, or groceries at two shops. Small, clean data that you collected yourself is impressive. Do it by hand; many websites forbid automated collection.

**Steps**

1. Write one question that a manager in that industry would pay to have answered.
2. Collect or download the data. Record where it came from and what you are allowed to do with it.
3. Answer the question using at least two ideas from this guide.
4. Write one page.

## Score each project out of 20

| | 0 to 1 | 2 to 3 | 4 to 5 |
|---|---|---|---|
| **Answer** | No recommendation | It is there, but buried | It is the first line, and it is clear |
| **Maths** | Errors | Right, but one method only | Checked two ways, like compared with like |
| **Honesty** | No limits given | General warnings | Names the biggest weakness and what it would change |
| **Clarity** | Jargon, many charts | Mostly clear | One chart, plain words, a stranger gets it |

Aim for 14 or more before you link to it on a resume. Ask someone else to score it too.
