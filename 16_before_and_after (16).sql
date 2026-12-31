-- Solution 16: Before and after a price cut
-- order: yes
WITH t AS (
    SELECT week, price, units,
           LAG(week)  OVER (ORDER BY week) AS prev_week,
           LAG(price) OVER (ORDER BY week) AS prev_price,
           LAG(units) OVER (ORDER BY week) AS prev_units
    FROM juice_sales
    WHERE store_id = 5 AND product_id = 5
)
SELECT week, prev_price, price, prev_units, units
FROM t
WHERE week - prev_week = 1 AND price < prev_price
ORDER BY (price - prev_price) / prev_price, week
LIMIT 5;
