-- Solution 14: Follow the money down
-- order: no
SELECT product_line,
       SUM(list_price * quantity) AS list_revenue,
       100.0 * (SUM(list_price * quantity) - SUM(invoice_discount))
             / SUM(list_price * quantity) AS invoice_pct,
       100.0 * (SUM(list_price * quantity) - SUM(invoice_discount)
                - SUM(volume_rebate) - SUM(early_payment_discount)
                - SUM(freight_absorbed))
             / SUM(list_price * quantity) AS pocket_pct
FROM b2b_invoices
GROUP BY product_line;
