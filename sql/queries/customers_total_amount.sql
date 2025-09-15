-- Получение информации о сумме товаров заказанных под каждого клиента
-- (Наименование клиента, сумма)
SELECT c.name AS customer_name,
       SUM(oi.price * oi.quantity) AS total_amount
FROM customers c
JOIN orders o ON o.customer_id = c.id
JOIN order_items oi ON oi.order_id = o.id
GROUP BY c.name;
