-- Homework — Mini-Exercise: Library Database (PostgreSQL)

-- 1. Create tables with constraints
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    copies INT DEFAULT 1 CHECK (copies >= 0)
);

CREATE TABLE members (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE
);

CREATE TABLE loans (
    member_id INT NOT NULL REFERENCES members(id),
    book_id INT NOT NULL REFERENCES books(id)
);

-- 2. Add books, members, and loans
INSERT INTO books (title) VALUES
('Wings of Fire'),
('Godan'),
('Malgudi Days');

INSERT INTO members (name, email) VALUES
('Anita', 'anita@example.com'),
('Bilal', 'bilal@example.com'),
('Chitra', 'chitra@example.com');

-- Anita (member 1) has books 1 and 2; Bilal (member 2) has books 1, 3 and 2
INSERT INTO loans (member_id, book_id) VALUES
(1, 1),
(1, 2),
(2, 1),
(2, 3),
(2, 2);

-- 3. Report 1: every member with the number of books on loan (num_books), sorted by name
-- Note: COUNT(l.book_id) ensures Chitra shows 0 instead of 1
SELECT m.name, COUNT(l.book_id) AS num_books
FROM members m
LEFT JOIN loans l ON m.id = l.member_id
GROUP BY m.id, m.name
ORDER BY m.name ASC;

-- 4. Report 2: members with 2 or more books (HAVING)
SELECT m.name, COUNT(l.book_id) AS num_books
FROM members m
INNER JOIN loans l ON m.id = l.member_id
GROUP BY m.id, m.name
HAVING COUNT(l.book_id) >= 2
ORDER BY m.name ASC;

-- 5. Try a loan for member 99 (this will fail with a foreign key error)
INSERT INTO loans (member_id, book_id) VALUES (99, 1);
-- Expected error:
-- ERROR: insert or update on table "loans" violates foreign key constraint "loans_member_id_fkey"
-- DETAIL: Key (member_id)=(99) is not present in table "members".
