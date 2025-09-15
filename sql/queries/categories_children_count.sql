-- Количество дочерних элементов первого уровня вложенности для категорий
SELECT parent.id   AS category_id,
       parent.name AS category_name,
       COUNT(child.id) AS children_count
FROM categories parent
LEFT JOIN categories child ON child.parent_id = parent.id
GROUP BY parent.id, parent.name;
