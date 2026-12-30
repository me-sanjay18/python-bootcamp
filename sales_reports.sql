-- Homework — Mini-Exercise: Sales Reports (PostgreSQL)

-- Query 1: Each city with its total amount (total), biggest first (INNER JOIN)
SELECT c.city, SUM(o.amount) AS total
FROM customers c
INNER JOIN orders o ON c.id = o.customer_id
GROUP BY c.city
ORDER BY total DESC;

-- Query 2: Each item with its number of orders (num_orders) and total, most orders first, then by item
SELECT item, COUNT(*) AS num_orders, SUM(amount) AS total
FROM orders
GROUP BY item
ORDER BY num_orders DESC, item ASC;
