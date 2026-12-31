-- Solution 05: Profit by tier
-- order: no
SELECT p.tier,
       SUM(s.price * s.units) AS revenue,
       SUM(s.price * s.units * s.margin_pct / 100.0) AS gross_profit,
       100.0 * SUM(s.price * s.units * s.margin_pct / 100.0)
             / SUM(s.price * s.units) AS gross_margin_pct
FROM juice_sales s
JOIN juice_products p ON p.product_id = s.product_id
GROUP BY p.tier;
