"""Assessment 8: compare query plans before and after indexing."""

import sqlite3


def print_plan(connection, title, sql):
    print(f"\n{title}")
    print("id | parent | notused | detail")
    print("-" * 64)
    for row in connection.execute("EXPLAIN QUERY PLAN " + sql):
        print(" | ".join(str(value) for value in row))


def setup(connection):
    connection.executescript(
        """
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            city VARCHAR(40) NOT NULL
        );

        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date DATE NOT NULL,
            amount DECIMAL(12, 2) NOT NULL
        );
        """
    )

    cities = ["Pune", "Mumbai", "Delhi", "Bengaluru"]
    customers = []
    for customer_id in range(1, 41):
        customers.append(
            (customer_id, f"Customer {customer_id}", cities[customer_id % 4])
        )
    connection.executemany(
        "INSERT INTO customers (customer_id, name, city) VALUES (?, ?, ?)",
        customers,
    )

    orders = []
    order_id = 1
    for customer_id in range(1, 41):
        for n in range(25):
            orders.append(
                (order_id, customer_id, f"2026-0{(n % 3) + 1}-10", 500 + n * 10)
            )
            order_id += 1
    connection.executemany(
        "INSERT INTO orders (order_id, customer_id, order_date, amount) VALUES (?, ?, ?, ?)",
        orders,
    )
    connection.commit()


FILTER_QUERY = "SELECT * FROM orders WHERE customer_id = 7"
JOIN_QUERY = """
SELECT c.name, o.order_id, o.amount
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
WHERE c.city = 'Pune'
"""


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)

    print("Orders loaded:", connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0])

    print_plan(connection, "1. Filter plan BEFORE index", FILTER_QUERY)
    print_plan(connection, "2. Join plan BEFORE index", JOIN_QUERY)

    connection.execute("CREATE INDEX idx_orders_customer_id ON orders(customer_id)")
    connection.commit()
    print("\nCreated index idx_orders_customer_id on orders(customer_id)")

    print_plan(connection, "3. Filter plan AFTER index", FILTER_QUERY)
    print_plan(connection, "4. Join plan AFTER index", JOIN_QUERY)

    print(
        """
When an index should NOT be used
- The table is very small, so a scan is already cheap.
- The query returns most of the table, so the index does not save work.
- The column changes often, and extra indexes slow down writes.
- The WHERE clause wraps the column in a function, so a normal index cannot help.
- The column has poor selectivity, such as a flag that is true for most rows.
"""
    )
    connection.close()


if __name__ == "__main__":
    main()
