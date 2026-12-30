-- Assignment - Menu / Inventory Updates (PostgreSQL)
-- Note: Replace `menu` with your table name if different.

-- 1. Add two items in one INSERT:
-- Paratha (id 15, Meal, 40, 25) and Thali (id 16, Meal, 90, 4)
INSERT INTO menu (id, item, category, price, stock) VALUES
(15, 'Paratha', 'Meal', 40, 25),
(16, 'Thali', 'Meal', 90, 4);

-- 2. Raise the price of every Snack by 1
UPDATE menu
SET price = price + 1
WHERE category = 'Snack';

-- 3. Record sales: Paratha stock down by 5, Thali stock down by 4
UPDATE menu
SET stock = stock - 5
WHERE item = 'Paratha';

UPDATE menu
SET stock = stock - 4
WHERE item = 'Thali';

-- 4. Delete every item whose stock is now 0, checking with SELECT first
SELECT *
FROM menu
WHERE stock = 0;

DELETE FROM menu
WHERE stock = 0;

-- 5. Show item, category, price and stock for all items, sorted by category and then item
SELECT item, category, price, stock
FROM menu
ORDER BY category ASC, item ASC;
