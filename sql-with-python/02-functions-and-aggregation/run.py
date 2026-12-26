"""Run Assessment 2 aggregation queries against SQLite."""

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
            (8, 'Vikram Rao', 'ME', 4, 71),
            (9, 'Pooja Nair', 'IT', 1, 64);
        """
    )


QUERIES = [
    ("1. Total student count", "SELECT COUNT(*) AS total_students FROM students"),
    ("2. Average marks", "SELECT ROUND(AVG(marks), 2) AS average_marks FROM students"),
    (
        "3. Highest and lowest marks",
        "SELECT MAX(marks) AS highest_marks, MIN(marks) AS lowest_marks FROM students",
    ),
    (
        "4. Department-wise average",
        """
        SELECT department, ROUND(AVG(marks), 2) AS average_marks
        FROM students
        GROUP BY department
        ORDER BY department
        """,
    ),
    (
        "5. Departments with average marks > 70",
        """
        SELECT department, ROUND(AVG(marks), 2) AS average_marks
        FROM students
        GROUP BY department
        HAVING AVG(marks) > 70
        ORDER BY average_marks DESC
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
