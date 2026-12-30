-- Assignment - Six Queries on the employees Table (PostgreSQL)

-- (1) Everyone in HR | Row count: ___
SELECT *
FROM employees
WHERE department = 'HR';

-- (2) Salary above 45000 in Sales or IT | Row count: ___
SELECT *
FROM employees
WHERE salary > 45000
  AND department IN ('Sales', 'IT');

-- (3) Names containing the letter e (case-insensitive) | Row count: ___
SELECT *
FROM employees
WHERE name ILIKE '%e%';

-- (4) Salary from 36000 to 52000 sorted high to low | Row count: ___
SELECT *
FROM employees
WHERE salary BETWEEN 36000 AND 52000
ORDER BY salary DESC;

-- (5) The 4 lowest salaries | Row count: ___
SELECT *
FROM employees
ORDER BY salary ASC
LIMIT 4;

-- (6) People not in Pune, sorted by city then name | Row count: ___
SELECT *
FROM employees
WHERE city <> 'Pune'
ORDER BY city ASC, name ASC;
