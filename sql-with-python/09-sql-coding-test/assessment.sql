-- Assessment 9: SQL Coding Test

DROP TABLE IF EXISTS readings;
DROP TABLE IF EXISTS staff_b;
DROP TABLE IF EXISTS staff_a;
DROP TABLE IF EXISTS employees;

CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name VARCHAR(50) NOT NULL,
    salary INT NOT NULL,
    hire_date DATE NOT NULL
);

INSERT INTO employees (emp_id, emp_name, salary, hire_date) VALUES
    (1, 'Asha Verma', 72000, '2024-03-12'),
    (2, 'Ravi Kumar', 68000, '2025-11-02'),
    (3, 'Meera Shah', 81000, '2026-08-20'),
    (4, 'Kabir Singh', 54000, '2026-10-05'),
    (5, 'Neha Iyer', 81000, '2023-01-15'),
    (6, 'Arjun Patel', 49000, '2026-12-01'),
    (7, 'Asha Verma', 72000, '2024-03-12');  -- duplicate row for cleanup practice

CREATE TABLE staff_a (
    emp_id INTEGER,
    emp_name VARCHAR(50),
    salary INT
);

CREATE TABLE staff_b (
    emp_id INTEGER,
    emp_name VARCHAR(50),
    salary INT
);

INSERT INTO staff_a VALUES
    (1, 'Asha Verma', 72000),
    (2, 'Ravi Kumar', 68000),
    (3, 'Meera Shah', 81000);

INSERT INTO staff_b VALUES
    (2, 'Ravi Kumar', 68000),
    (3, 'Meera Shah', 81000),
    (8, 'Sara Khan', 60000);

CREATE TABLE readings (
    reading_id INTEGER PRIMARY KEY,
    sensor_value INT NOT NULL
);

INSERT INTO readings (reading_id, sensor_value) VALUES
    (1, 10),
    (2, 10),
    (3, 12),
    (4, 15),
    (5, 15),
    (6, 15),
    (7, 9);

-- 1. Nth highest salary (example: 2nd highest). Change :n as needed.
-- SQLite uses a bound parameter or a literal. Here n = 2.
SELECT DISTINCT salary AS nth_highest_salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;

-- Same idea with a window function, which is easy to generalize:
SELECT salary AS second_highest_salary
FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
    FROM employees
)
WHERE rnk = 2
LIMIT 1;

-- 2. Remove duplicate records, keeping the lowest emp_id.
DELETE FROM employees
WHERE emp_id NOT IN (
    SELECT MIN(emp_id)
    FROM employees
    GROUP BY emp_name, salary, hire_date
);

-- 3. Records common to two tables
SELECT emp_id, emp_name, salary FROM staff_a
INTERSECT
SELECT emp_id, emp_name, salary FROM staff_b;

-- 4. Employees hired in the last 6 months
SELECT emp_id, emp_name, hire_date
FROM employees
WHERE hire_date >= date('now', '-6 months')
ORDER BY hire_date DESC;

-- 5. Continuous duplicate values using a window function
SELECT reading_id, sensor_value
FROM (
    SELECT
        reading_id,
        sensor_value,
        LAG(sensor_value) OVER (ORDER BY reading_id) AS previous_value
    FROM readings
)
WHERE sensor_value = previous_value;
