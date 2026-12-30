-- Problem 10 — A Library With Linked Tables (PostgreSQL)

-- Create and connect to library_db
CREATE DATABASE library_db;
\c library_db;

-- 1. Create three tables: books, members, and loans
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    author VARCHAR(100) NOT NULL
);

CREATE TABLE members (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE loans (
    member_id INT REFERENCES members(id),
    book_id INT REFERENCES books(id)
);

-- 2. Insert 4 books
INSERT INTO books (title, author) VALUES
('The Alchemist', 'Paulo Coelho'),
('Atomic Habits', 'James Clear'),
('1984', 'George Orwell'),
('Clean Code', 'Robert C. Martin');

-- 3. Insert 3 members
INSERT INTO members (name) VALUES
('Asha'),
('Rohit'),
('Kabir');

-- 4. Insert 3 loans
-- member 1 borrowed book 2
-- member 2 borrowed book 1
-- member 1 borrowed book 3
INSERT INTO loans (member_id, book_id) VALUES
(1, 2),
(2, 1),
(1, 3);

-- 5. Run SELECT * on each table
SELECT * FROM books;
SELECT * FROM members;
SELECT * FROM loans;

-- 6. On paper (using the IDs): who borrowed which book title
-- Loan (1, 2) -> Member 1 (Asha) borrowed Book 2 (Atomic Habits)
-- Loan (2, 1) -> Member 2 (Rohit) borrowed Book 1 (The Alchemist)
-- Loan (1, 3) -> Member 1 (Asha) borrowed Book 3 (1984)
