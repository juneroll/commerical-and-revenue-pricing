# Exam 2: Working with data

**Take it after Chapter 10. 90 minutes. Open book.** You may use your own exercise files, the data dictionary and web search, as you would at work. Do not look in `solutions/`. The pass mark is 80%, which is 10 of 12.

Save each query as `exams/answers/q01.sql` and so on, so you can find your mistakes afterwards. Type the answers into `exams/answers/exam2.json`, then run `python check.py exam2`.

Unless a question says otherwise, "kept" bookings have `is_canceled = 0`, and ADR is revenue divided by nights with `adr > 0` and `nights > 0`.

1. How many rows in `juice_sales` show Dominick's 64oz (product 10) selling for less than $1.00?
2. Which product has the biggest percent gap between its plain average price and the average price paid? Give the `product_id`.
3. What was the gross margin on Dominick's 128oz (product 11) across all sales, in percent?
4. Take the five stores with the highest median income. What percent of their juice revenue came from the premium tier?
5. What was the City Hotel's ADR for stays arriving in July 2017?
6. What percent of the Resort Hotel's kept nights for 2016 arrivals came from the Online TA segment?
7. Among bookings with deposit type "No Deposit" made more than 180 days ahead, what percent were canceled?
8. What was the shop's revenue in November 2011, using clean lines only (quantity > 0 and unit_price > 0)?
9. For shop product 22423, a cake stand, how much less per unit did buyers of 16 or more pay than buyers of 1 to 15? Give a percent. Use average price paid.
10. In the South region, how many dollars of extra invoice discount did Emery give, compared with what Emery would have given at the combined discount rate of Devon and Finley?
11. For Dominick's 64oz (product 10), across all stores, how many times did the price fall by 20% or more from one week to the very next week?
12. What is the controlled elasticity of Tropicana 64oz (product 4)? Use your own `controlled_elasticity` function. Two decimals.
