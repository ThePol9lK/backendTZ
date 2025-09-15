-- Категории
INSERT INTO categories (name, parent_id) VALUES ('Электроника', NULL);
INSERT INTO categories (name, parent_id) VALUES ('Смартфоны', 1);
INSERT INTO categories (name, parent_id) VALUES ('Ноутбуки', 1);
INSERT INTO categories (name, parent_id) VALUES ('Бытовая техника', NULL);
INSERT INTO categories (name, parent_id) VALUES ('Холодильники', 4);

-- Товары
INSERT INTO products (name, price, stock, category_id)
VALUES
 ('iPhone 14', 1000.00, 10, 2),
 ('Samsung Galaxy S22', 800.00, 15, 2),
 ('MacBook Pro', 2000.00, 5, 3),
 ('Lenovo ThinkPad', 1500.00, 8, 3),
 ('LG Холодильник', 1200.00, 3, 5);

-- Клиенты
INSERT INTO customers (name, address)
VALUES
 ('ООО Ромашка', 'Москва, ул. Ленина, 1'),
 ('ИП Иванов', 'Санкт-Петербург, Невский пр., 10');

-- Заказы
INSERT INTO orders (customer_id, created_at)
VALUES
 (1, NOW() - INTERVAL '10 days'),
 (2, NOW() - INTERVAL '5 days');

-- Позиции заказов
INSERT INTO order_items (order_id, product_id, quantity, price)
VALUES
 (1, 1, 2, 1000.00),
 (1, 3, 1, 2000.00),
 (2, 2, 3, 800.00),
 (2, 5, 1, 1200.00);
