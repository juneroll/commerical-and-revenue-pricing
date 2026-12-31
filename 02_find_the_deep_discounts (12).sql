-- Solution 02: Find the deep discounts
-- order: yes
SELECT week, price, units
FROM juice_sales
WHERE store_id = 5 AND product_id = 5 AND price < 1.70
ORDER BY price, week;
