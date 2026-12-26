"""Assessment 5: constraints, index, view, and Python-side enforcement."""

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
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        """
        CREATE TABLE users (
            user_id INTEGER PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            email VARCHAR(100) NOT NULL UNIQUE,
            password VARCHAR(100) NOT NULL
        );

        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            amount DECIMAL(10, 2) NOT NULL,
            order_date DATE NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        );

        CREATE INDEX idx_users_email ON users(email);

        INSERT INTO users (user_id, name, email, password) VALUES
            (1, 'Asha Verma', 'asha@example.com', 'hashed-pass-1'),
            (2, 'Ravi Kumar', 'ravi@example.com', 'hashed-pass-2'),
            (3, 'Meera Shah', 'meera@example.com', 'hashed-pass-3');

        INSERT INTO orders (order_id, user_id, amount, order_date) VALUES
            (1, 1, 1200.00, '2026-01-10'),
            (2, 1, 800.50, '2026-02-02'),
            (3, 2, 450.00, '2026-02-14');

        CREATE VIEW user_order_summary AS
        SELECT
            u.user_id,
            u.name,
            u.email,
            COUNT(o.order_id) AS order_count,
            COALESCE(SUM(o.amount), 0) AS total_amount
        FROM users u
        LEFT JOIN orders o ON o.user_id = u.user_id
        GROUP BY u.user_id, u.name, u.email;
        """
    )


def expect_integrity_error(connection, title, sql, params=()):
    try:
        connection.execute(sql, params)
        connection.commit()
        print(f"\n{title}: FAILED (constraint was not enforced)")
    except sqlite3.IntegrityError as error:
        connection.rollback()
        print(f"\n{title}: caught {error}")


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)

    print_result("Users", connection.execute("SELECT user_id, name, email FROM users"))
    print_result("Orders", connection.execute("SELECT * FROM orders"))
    print_result(
        "View: user_order_summary",
        connection.execute("SELECT * FROM user_order_summary ORDER BY user_id"),
    )

    expect_integrity_error(
        connection,
        "Duplicate email",
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        ("Copy Asha", "asha@example.com", "another-pass"),
    )
    expect_integrity_error(
        connection,
        "NULL password",
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        ("No Password", "nopass@example.com", None),
    )
    expect_integrity_error(
        connection,
        "Foreign key violation",
        "INSERT INTO orders (user_id, amount, order_date) VALUES (?, ?, ?)",
        (99, 100.00, "2026-03-01"),
    )

    connection.close()


if __name__ == "__main__":
    main()
