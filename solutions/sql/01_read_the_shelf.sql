-- Solution 01: Read the shelf
-- order: yes
SELECT product_name, size_oz, tier
FROM juice_products
ORDER BY size_oz DESC, product_name;
