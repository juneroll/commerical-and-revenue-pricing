# Exam 3: Mock interview

**Take it in week 12, or a week before a real interview.** It copies the shape candidates describe on Glassdoor: a timed Excel screen, a data case, then a conversation. Do it in one sitting and record part C on your phone.

Create the file first by running `python scripts/make_excel_pack.py`. Everything uses `excel_pack/exam3_case.csv`: Florida's Natural 64oz, in 24 real Chicago stores, over 121 weeks in the early 1990s.

## Part A. Excel screen (30 minutes, 6 answers)

Use Excel or Google Sheets only. Answers go in `exams/answers/exam3_screen.json`; mark them with `python check.py exam3`.

- **s1.** Total revenue.
- **s2.** Average price paid per unit.
- **s3.** Overall gross margin, in percent.
- **s4.** Average units in featured weeks divided by average units in weeks that were not featured.
- **s5.** Percent of all units sold in ordinary weeks (`on_deal = 0` and `featured = 0`).
- **s6.** In ordinary weeks only: what percent of volume could you lose after a 5% price rise before gross profit falls? Give a positive number.

## Part B. The case (60 minutes)

> The juice category manager wants to raise the everyday price of Florida's Natural 64oz by 5% in all stores. She says it is a premium brand and shoppers will not notice. She needs your recommendation today.

Write one page: your recommendation, the two or three numbers behind it, what could prove you wrong, and what happens next. Include one chart. Any tool is allowed.

## Part C. The conversation (10 minutes, recorded)

Present your page in three minutes. Then answer these out loud, without notes:

1. How sure are you about that elasticity, and what would change it?
2. The category manager disagrees with you. What do you say?
3. What data would you ask for if you had another week?
4. What would you do if you found an error in your numbers after she had acted on them?

## Score yourself (100 points)

Wait a day, then score your page and recording honestly. Better still, swap with a friend.

| Part | Points | Full marks look like this |
|---|---|---|
| Excel screen | 30 | 5 points for each correct answer |
| Clear recommendation | 15 | The first sentence says what to do. A busy person could stop there. |
| Right numbers | 20 | Uses break-even, uses ordinary weeks, and compares like with like across stores |
| Honest about doubt | 15 | Says how wrong the estimate could be and what that would change |
| Practical next step | 10 | Says what happens now. If it is a test, says how big it must be to give a clear answer |
| Delivery | 10 | Three minutes or less, plain words, no reading aloud, no jargon left unexplained |

70 or more: you are ready for real interviews. Below 70: redo your weakest part next week. The model answer is in `solutions/exams/exam3_model_answer.md`. Read it only after you have scored yourself.
