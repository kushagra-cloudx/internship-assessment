"""Assessment 9: common SQL coding-test queries."""

import sqlite3


def print_result(title, cursor):
    rows = cursor.fetchall()
    columns = [item[0] for item in cursor.description]
    print(f"\n{title}")
    print(" | ".join(columns))
    print("-" * 56)
    for row in rows:
        print(" | ".join(str(value) for value in row))


def setup(connection):
    connection.executescript(
        """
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
            (7, 'Asha Verma', 72000, '2024-03-12');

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
        """
    )


def nth_highest_salary(connection, n):
    """Return the nth highest distinct salary. n starts at 1."""
    if n < 1:
        raise ValueError("n must be 1 or greater")
    row = connection.execute(
        """
        SELECT DISTINCT salary
        FROM employees
        ORDER BY salary DESC
        LIMIT 1 OFFSET ?
        """,
        (n - 1,),
    ).fetchone()
    return None if row is None else row[0]


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)

    print("\n1. Nth highest salary")
    for n in (1, 2, 3):
        print(f"   n={n}: {nth_highest_salary(connection, n)}")

    print_result(
        "1b. Second highest salary with DENSE_RANK",
        connection.execute(
            """
            SELECT salary AS second_highest_salary
            FROM (
                SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
                FROM employees
            )
            WHERE rnk = 2
            LIMIT 1
            """
        ),
    )

    print_result(
        "Employees before removing duplicates",
        connection.execute("SELECT * FROM employees ORDER BY emp_id"),
    )
    connection.execute(
        """
        DELETE FROM employees
        WHERE emp_id NOT IN (
            SELECT MIN(emp_id)
            FROM employees
            GROUP BY emp_name, salary, hire_date
        )
        """
    )
    connection.commit()
    print_result(
        "2. Employees after removing duplicates",
        connection.execute("SELECT * FROM employees ORDER BY emp_id"),
    )

    print_result(
        "3. Records common to staff_a and staff_b",
        connection.execute(
            """
            SELECT emp_id, emp_name, salary FROM staff_a
            INTERSECT
            SELECT emp_id, emp_name, salary FROM staff_b
            """
        ),
    )

    print_result(
        "4. Employees hired in the last 6 months",
        connection.execute(
            """
            SELECT emp_id, emp_name, hire_date
            FROM employees
            WHERE hire_date >= date('now', '-6 months')
            ORDER BY hire_date DESC
            """
        ),
    )

    print_result(
        "5. Continuous duplicate sensor values",
        connection.execute(
            """
            SELECT reading_id, sensor_value
            FROM (
                SELECT
                    reading_id,
                    sensor_value,
                    LAG(sensor_value) OVER (ORDER BY reading_id) AS previous_value
                FROM readings
            )
            WHERE sensor_value = previous_value
            """
        ),
    )

    connection.close()


if __name__ == "__main__":
    main()
