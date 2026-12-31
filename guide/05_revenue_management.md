# 5. Revenue management: when supply runs out

**Why this chapter matters.** Airlines, hotels, theme parks, cruise lines and car rental firms all run on these ideas, and they run some of the best-organized internships. The thinking also helps anywhere capacity is limited, from delivery slots to concert seats.

## What makes these businesses different

Three things have to be true:

1. **The supply is fixed.** A hotel cannot add rooms for a busy Saturday.
2. **It expires.** Tonight's empty room can never be sold again.
3. **Customers differ.** Some book early and hunt for bargains. Others book late and will pay more.

Put together, they create the central question: **do I sell this room cheaply now, or hold it for someone who may pay more later?** Sell too early and you turn away the late, high-paying guest. Hold too long and the room stays empty.

## The three numbers

| Name | How to work it out | What it tells you |
|---|---|---|
| **Occupancy** | Rooms sold / rooms available | How full you are |
| **ADR** (average daily rate) | Room revenue / rooms sold | How well you are charging |
| **RevPAR** (revenue per available room) | Room revenue / rooms available, or occupancy x ADR | Both together |

Why three? Because either of the first two can fool you. A hotel can fill every room by charging $20, or claim a splendid ADR by selling one suite. RevPAR catches both tricks. It still ignores the cost of cleaning the rooms, so profit has the final word.

## Watch it happen in real data

These are two real hotels in Portugal, from the 119,390 bookings in your database.

![ADR by month in 2016: the resort goes from 46 to 177 euros, the city hotel stays between 78 and 120](img/adr.svg)

The resort charges almost four times as much in August as in January. The city hotel is much steadier, because business and city visits happen all year. Same industry, same tools, different customers, different pricing.

## The booking curve

The **booking curve** shows how far ahead each kind of customer books. It tells you how long you can afford to wait.

| Segment | Nights booked 90 or more days ahead | Booked in the last 7 days | Average nightly rate | Canceled |
|---|---|---|---|---|
| Groups | 59% | 4% | €77 | 61% |
| Offline travel agents | 59% | 5% | €84 | 34% |
| Online travel agents | 39% | 12% | €116 | 37% |
| Direct | 33% | 25% | €126 | 15% |
| Corporate | 4% | 44% | €68 | 19% |

*Nights and rates use kept bookings from both hotels. The last column uses all bookings.*

Read the first and fourth rows together. Groups book early, pay little and often cancel. Direct guests book later, pay the most and usually turn up. If you let groups fill the hotel in spring, you will turn away direct guests in summer.

## How many rooms to hold back

In 1972 an analyst called Ken Littlewood gave a simple rule for two rates, and it is still the starting point. **Hold a room for a high-rate guest as long as the chance of selling it to one is higher than the low rate divided by the high rate.**

Say the low rate is $100, the high rate is $200, and late demand at the high rate averages 50 rooms, give or take 15.

- The ratio is 100 / 200 = 50%.
- There is a 50% chance that late demand goes above 50 rooms.
- So hold back **50 rooms** and sell the rest cheaply.

If the high rate were $400, the ratio would be 25%, and you would hold back about 60. The more valuable the late guest, the more empty-room risk is worth taking. You will write this rule in Python in Chapter 10.

## A trap in the data

The bookings table has a column called `deposit_type`. Look at the cancellation rates:

- No deposit: 28% canceled
- Non-refundable deposit: **99% canceled**

Does asking for a non-refundable deposit make people cancel? That makes no sense. Almost all of these bookings came from groups and offline travel agents, and the pattern probably says more about how those bookings were made and recorded than about guests changing their minds.

The lesson is worth more than the hotel. **When a number looks absurd, do not explain it. Investigate it.** Anyone who puts "drop non-refundable deposits" on a slide because of that 99% will not be asked to present again.

## Self-test

1. A 120-room hotel sells 90 rooms for a total of $13,500. What are its occupancy, ADR and RevPAR?
2. Why can a hotel with higher occupancy make less money?
3. The low rate is $150 and the high rate is $200. Do you hold back many rooms or few? Why?
4. Why does a resort's price vary more over the year than a city hotel's?

<details markdown="1"><summary>Check your answers</summary>

1. Occupancy 75%, ADR $150, RevPAR $112.50.
2. It may have filled rooms with low rates, and each extra guest costs money to serve.
3. Few. The ratio is 75%, so you only hold a room when a late sale is very likely. The high rate is not much better than the low one, so waiting is not worth much risk.
4. Vacation demand is seasonal, while business and city trips are spread over the year.

</details>

**Now do:** SQL exercises 7 to 10.
