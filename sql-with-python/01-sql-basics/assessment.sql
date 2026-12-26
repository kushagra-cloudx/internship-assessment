-- Assessment 1: SQL Basics
-- SQLite-friendly schema. VARCHAR and INT are accepted by SQLite.

DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(30) NOT NULL,
    year INT NOT NULL,
    marks INT NOT NULL
);

INSERT INTO students (student_id, name, department, year, marks) VALUES
    (1, 'Asha Verma', 'CSE', 2, 88),
    (2, 'Ravi Kumar', 'ECE', 3, 74),
    (3, 'Meera Shah', 'CSE', 2, 91),
    (4, 'Kabir Singh', 'ME', 1, 67),
    (5, 'Neha Iyer', 'CSE', 4, 79),
    (6, 'Arjun Patel', 'ECE', 2, 82),
    (7, 'Sara Khan', 'IT', 3, 95),
    (8, 'Vikram Rao', 'ME', 4, 71);

-- 1. Show all records
SELECT * FROM students;

-- 2. Name and department only
SELECT name, department FROM students;

-- 3. Students with marks greater than 75
SELECT * FROM students WHERE marks > 75;

-- 4. Students from the CSE department
SELECT * FROM students WHERE department = 'CSE';

-- 5. Sort by marks descending
SELECT * FROM students ORDER BY marks DESC;

-- 6. Top 3 scorers
SELECT * FROM students ORDER BY marks DESC LIMIT 3;
