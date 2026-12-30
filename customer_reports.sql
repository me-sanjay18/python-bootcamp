-- HOMEWORK — Mini-Exercise: Customer Reports (PostgreSQL)

-- Report 1: customer name and item for Pune customers' orders, sorted by name and then item (INNER JOIN)
SELECT c.name, o.item
FROM customers c
INNER JOIN orders o ON c.id = o.customer_id
WHERE c.city = 'Pune'
ORDER BY c.name ASC, o.item ASC;

-- Report 2: name and city of customers who never ordered, sorted by name (LEFT JOIN, IS NULL)
SELECT c.name, c.city
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.id IS NULL
ORDER BY c.name ASC;

-- Report 3: id, item and amount of orders with no customer, sorted by amount (RIGHT JOIN, IS NULL)
SELECT o.id, o.item, o.amount
FROM customers c
RIGHT JOIN orders o ON c.id = o.customer_id
WHERE c.id IS NULL
ORDER BY o.amount ASC;

-- Report 4: every customer with their orders: name, item and amount, sorted by name and then amount (LEFT JOIN)
SELECT c.name, o.item, o.amount
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
ORDER BY c.name ASC, o.amount ASC;
