-- Топ-5 самых покупаемых товаров за последний месяц
-- (Наименование товара, Категория 1-го уровня, Количество проданных штук)
CREATE OR REPLACE VIEW top5_products_last_month AS
WITH RECURSIVE cat_root AS (
    SELECT id AS id, id AS root_id
    FROM categories
    WHERE parent_id IS NULL
    UNION ALL
    SELECT c.id AS id, cr.root_id
    FROM categories c
    JOIN cat_root cr ON c.parent_id = cr.id
)
SELECT p.name AS product_name,
       r.name AS root_category,
       SUM(oi.quantity) AS total_sold
FROM order_items oi
JOIN orders o ON o.id = oi.order_id
JOIN products p ON p.id = oi.product_id
LEFT JOIN cat_root cr ON cr.id = p.category_id
LEFT JOIN categories r ON r.id = cr.root_id
WHERE o.created_at >= (NOW() - INTERVAL '30 days')
GROUP BY p.name, r.name
ORDER BY total_sold DESC
LIMIT 5;
