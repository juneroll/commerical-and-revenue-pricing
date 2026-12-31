-- Solution 13: The quantity discount
-- order: no
SELECT CASE WHEN quantity <= 5 THEN '1-5'
            WHEN quantity <= 11 THEN '6-11'
            WHEN quantity <= 31 THEN '12-31'
            WHEN quantity <= 63 THEN '32-63'
            ELSE '64+' END AS quantity_group,
       COUNT(*) AS line_count,
       SUM(quantity) AS units,
       SUM(quantity * unit_price) / SUM(quantity) AS paid_avg_price
FROM shop_lines
WHERE stock_code = '85123A' AND quantity > 0 AND unit_price > 0
GROUP BY quantity_group;
