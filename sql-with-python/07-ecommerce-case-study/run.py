"""Assessment 7: e-commerce queries on SQLite."""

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
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            name VARCHAR(50) NOT NULL,
            city VARCHAR(40) NOT NULL
        );

        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            product_name VARCHAR(60) NOT NULL,
            price DECIMAL(10, 2) NOT NULL
        );

        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date DATE NOT NULL,
            amount DECIMAL(12, 2) NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE order_items (
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            PRIMARY KEY (order_id, product_id),
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );

        INSERT INTO customers (customer_id, name, city) VALUES
            (1, 'Asha Verma', 'Pune'),
            (2, 'Ravi Kumar', 'Bengaluru'),
            (3, 'Meera Shah', 'Mumbai'),
            (4, 'Kabir Singh', 'Pune'),
            (5, 'Neha Iyer', 'Delhi'),
            (6, 'Arjun Patel', 'Mumbai'),
            (7, 'Sara Khan', 'Hyderabad');

        INSERT INTO products (product_id, product_name, price) VALUES
            (1, 'Laptop', 55000.00),
            (2, 'Phone', 22000.00),
            (3, 'Headphones', 2500.00),
            (4, 'Keyboard', 1800.00),
            (5, 'Monitor', 12000.00);

        INSERT INTO orders (order_id, customer_id, order_date, amount) VALUES
            (1, 1, '2026-01-12', 55000.00),
            (2, 1, '2026-02-03', 2500.00),
            (3, 2, '2026-01-20', 22000.00),
            (4, 3, '2026-02-18', 67000.00),
            (5, 3, '2026-03-02', 1800.00),
            (6, 4, '2026-03-11', 12000.00),
            (7, 6, '2026-01-28', 44000.00),
            (8, 6, '2026-03-15', 2500.00);

        INSERT INTO order_items (order_id, product_id, quantity) VALUES
            (1, 1, 1),
            (2, 3, 1),
            (3, 2, 1),
            (4, 1, 1),
            (4, 5, 1),
            (5, 4, 1),
            (6, 5, 1),
            (7, 2, 2),
            (8, 3, 1);
        """
    )


QUERIES = [
    (
        "1. Total orders per customer",
        """
        SELECT c.name, COUNT(o.order_id) AS total_orders
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.customer_id
        GROUP BY c.customer_id, c.name
        ORDER BY total_orders DESC, c.name
        """,
    ),
    (
        "2. Customers who never ordered",
        """
        SELECT c.customer_id, c.name, c.city
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.customer_id
        WHERE o.order_id IS NULL
        """,
    ),
    (
        "3. Highest-selling product",
        """
        SELECT p.product_name, SUM(oi.quantity) AS units_sold
        FROM order_items oi
        JOIN products p ON p.product_id = oi.product_id
        GROUP BY p.product_id, p.product_name
        ORDER BY units_sold DESC
        LIMIT 1
        """,
    ),
    (
        "4. Monthly sales report",
        """
        SELECT strftime('%Y-%m', order_date) AS month, SUM(amount) AS monthly_sales
        FROM orders
        GROUP BY month
        ORDER BY month
        """,
    ),
    (
        "5. Customers with total purchases > 50,000",
        """
        SELECT c.name, SUM(o.amount) AS total_purchases
        FROM customers c
        JOIN orders o ON o.customer_id = c.customer_id
        GROUP BY c.customer_id, c.name
        HAVING SUM(o.amount) > 50000
        """,
    ),
    (
        "6. Top 3 cities by revenue",
        """
        SELECT c.city, SUM(o.amount) AS revenue
        FROM customers c
        JOIN orders o ON o.customer_id = c.customer_id
        GROUP BY c.city
        ORDER BY revenue DESC
        LIMIT 3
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
