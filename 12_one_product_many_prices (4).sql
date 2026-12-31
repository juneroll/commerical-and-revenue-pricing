-- Solution 12: One product, many prices
-- order: yes
SELECT stock_code, COUNT(*) AS line_count,
       MIN(unit_price) AS min_price, MAX(unit_price) AS max_price
FROM shop_lines
WHERE quantity > 0 AND unit_price > 0
GROUP BY stock_code
HAVING COUNT(*) >= 1000
ORDER BY MAX(unit_price) / MIN(unit_price) DESC, stock_code
LIMIT 10;
