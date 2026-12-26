"""Run Assessment 1 queries against an in-memory SQLite database."""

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
            (8, 'Vikram Rao', 'ME', 4, 71);
        """
    )


QUERIES = [
    ("1. All records", "SELECT * FROM students"),
    ("2. Name and department", "SELECT name, department FROM students"),
    ("3. Marks greater than 75", "SELECT * FROM students WHERE marks > 75"),
    ("4. CSE department", "SELECT * FROM students WHERE department = 'CSE'"),
    ("5. Sorted by marks descending", "SELECT * FROM students ORDER BY marks DESC"),
    ("6. Top 3 scorers", "SELECT * FROM students ORDER BY marks DESC LIMIT 3"),
]


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)
    for title, sql in QUERIES:
        print_result(title, connection.execute(sql))
    connection.close()


if __name__ == "__main__":
    main()
