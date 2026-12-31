-- Solution 11: Clean the receipts
-- order: no
SELECT COUNT(*) AS total_lines,
       SUM(CASE WHEN invoice_no LIKE 'C%' THEN 1 ELSE 0 END) AS canceled_lines,
       SUM(CASE WHEN quantity <= 0 THEN 1 ELSE 0 END) AS bad_quantity,
       SUM(CASE WHEN unit_price <= 0 THEN 1 ELSE 0 END) AS bad_price,
       SUM(CASE WHEN quantity > 0 AND unit_price > 0 THEN 1 ELSE 0 END) AS clean_lines
FROM shop_lines;
