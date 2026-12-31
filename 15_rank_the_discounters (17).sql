-- Solution 15: Rank the discounters
-- order: yes
WITH rep AS (
    SELECT region, sales_rep,
           100.0 * SUM(invoice_discount) / SUM(list_price * quantity) AS discount_pct
    FROM b2b_invoices
    GROUP BY region, sales_rep
)
SELECT region, sales_rep, discount_pct,
       RANK() OVER (PARTITION BY region ORDER BY discount_pct DESC) AS rank_in_region
FROM rep
ORDER BY region, rank_in_region;
