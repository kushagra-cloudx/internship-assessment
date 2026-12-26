"""Run Assessment 4 subquery examples against SQLite."""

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
            salary INT NOT NULL
        );

        INSERT INTO departments (dept_id, dept_name) VALUES
            (1, 'Engineering'),
            (2, 'HR'),
            (3, 'Sales');

        INSERT INTO employees (emp_id, emp_name, dept_id, salary) VALUES
            (1, 'Amit', 1, 72000),
            (2, 'Priya Das', 1, 68000),
            (3, 'Rohit Jain', 1, 54000),
            (4, 'Sneha Kapoor', 2, 45000),
            (5, 'Farhan Ali', 3, 81000),
            (6, 'Divya Menon', 3, 49000),
            (7, 'Nikhil Bose', 2, 63000);
        """
    )


QUERIES = [
    (
        "1. Employees earning above average salary",
        """
        SELECT emp_name, salary
        FROM employees
        WHERE salary > (SELECT AVG(salary) FROM employees)
        """,
    ),
    (
        "2. Department with the highest total salary",
        """
        SELECT d.dept_name, SUM(e.salary) AS total_salary
        FROM employees e
        JOIN departments d ON e.dept_id = d.dept_id
        GROUP BY d.dept_name
        HAVING SUM(e.salary) = (
            SELECT MAX(dept_total)
            FROM (
                SELECT SUM(salary) AS dept_total
                FROM employees
                WHERE dept_id IS NOT NULL
                GROUP BY dept_id
            )
        )
        """,
    ),
    (
        "3. Employee with the second highest salary",
        """
        SELECT emp_name, salary
        FROM employees
        WHERE salary = (
            SELECT MAX(salary)
            FROM employees
            WHERE salary < (SELECT MAX(salary) FROM employees)
        )
        """,
    ),
    (
        "4. Employees in the same department as Amit",
        """
        SELECT emp_name, dept_id, salary
        FROM employees
        WHERE dept_id = (
            SELECT dept_id FROM employees WHERE emp_name = 'Amit'
        )
        """,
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
