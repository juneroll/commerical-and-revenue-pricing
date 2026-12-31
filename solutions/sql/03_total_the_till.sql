-- Solution 03: Total the till
-- order: no
SELECT product_id, SUM(units) AS total_units, SUM(price * units) AS revenue
FROM juice_sales
GROUP BY product_id;
