"""Run Assessment 3 join queries against SQLite."""

import sqlite3


def print_result(title, cursor):
    rows = cursor.fetchall()
    columns = [item[0] for item in cursor.description]
    print(f"\n{title}")
    print(" | ".join(columns))
    print("-" * 48)
    for row in rows:
        print(" | ".join(str(value) for value in row))


def setup(connection):
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        """
        CREATE TABLE departments (
            dept_id INTEGER PRIMARY KEY,
            dept_name VARCHAR(50) NOT NULL
        );

        CREATE TABLE employees (
            emp_id INTEGER PRIMARY KEY,
            emp_name VARCHAR(50) NOT NULL,
            dept_id INTEGER,
            salary INT NOT NULL,
            FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
        );

        INSERT INTO departments (dept_id, dept_name) VALUES
            (1, 'Engineering'),
            (2, 'HR'),
            (3, 'Sales'),
            (4, 'Finance');

        INSERT INTO employees (emp_id, emp_name, dept_id, salary) VALUES
            (1, 'Amit Sharma', 1, 72000),
            (2, 'Priya Das', 1, 68000),
            (3, 'Rohit Jain', 1, 54000),
            (4, 'Sneha Kapoor', 2, 45000),
            (5, 'Farhan Ali', 3, 51000),
            (6, 'Divya Menon', 3, 49000),
            (7, 'Nikhil Bose', 4, 63000),
            (8, 'Leela Nair', NULL, 40000);
        """
    )


QUERIES = [
    (
        "1. Employee name with department name",
        """
        SELECT e.emp_name, d.dept_name
        FROM employees e
        LEFT JOIN departments d ON e.dept_id = d.dept_id
        """,
    ),
    (
        "2. Salary greater than 50,000",
        "SELECT emp_name, salary FROM employees WHERE salary > 50000",
    ),
    (
        "3. Department-wise total salary",
        """
        SELECT d.dept_name, SUM(e.salary) AS total_salary
        FROM departments d
        JOIN employees e ON e.dept_id = d.dept_id
        GROUP BY d.dept_name
        """,
    ),
    (
        "4. Departments with more than 2 employees",
        """
        SELECT d.dept_name, COUNT(*) AS employee_count
        FROM departments d
        JOIN employees e ON e.dept_id = d.dept_id
        GROUP BY d.dept_name
        HAVING COUNT(*) > 2
        """,
    ),
    (
        "5. Employees without a department",
        "SELECT emp_id, emp_name, salary FROM employees WHERE dept_id IS NULL",
    ),
]


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)
    for title, sql in QUERIES:
        print_result(title, connection.execute(sql))
    connection.close()


if __name__ == "__main__":
    main()
