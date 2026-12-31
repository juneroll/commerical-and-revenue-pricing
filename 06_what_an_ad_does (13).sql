-- Solution 06: What an ad does to sales
-- order: no
SELECT product_id,
       AVG(CASE WHEN featured = 1 THEN units END) AS units_featured,
       AVG(CASE WHEN featured = 0 AND on_deal = 0 THEN units END) AS units_ordinary,
       AVG(CASE WHEN featured = 1 THEN units END)
         / AVG(CASE WHEN featured = 0 AND on_deal = 0 THEN units END) AS lift
FROM juice_sales
GROUP BY product_id;
