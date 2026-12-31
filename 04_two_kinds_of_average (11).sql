-- Solution 04: Two kinds of average price
-- order: no
SELECT product_id,
       AVG(price) AS simple_avg_price,
       SUM(price * units) / SUM(units) AS paid_avg_price
FROM juice_sales
GROUP BY product_id;
