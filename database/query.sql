
-- ✅ Low stock alert
SELECT p.product_name, f.stock_quantity, f.reorder_level
FROM fact_inventory f
JOIN dim_product p 
ON f.product_id = p.product_id
WHERE f.stock_quantity < f.reorder_level;

SELECT COUNT(*) FROM dim_product;
