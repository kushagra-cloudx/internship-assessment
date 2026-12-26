"""Assessment 10: mess management schema, sample data, queries, and indexes."""

import sqlite3


def print_result(title, cursor):
    rows = cursor.fetchall()
    columns = [item[0] for item in cursor.description]
    print(f"\n{title}")
    print(" | ".join(columns))
    print("-" * 64)
    if not rows:
        print("(no rows)")
        return
    for row in rows:
        print(" | ".join(str(value) for value in row))


def print_plan(connection, title, sql, params=()):
    print(f"\n{title}")
    for row in connection.execute("EXPLAIN QUERY PLAN " + sql, params):
        print("  ", row[-1])


def setup(connection):
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(
        """
        CREATE TABLE students (
            student_id INTEGER PRIMARY KEY,
            name VARCHAR(60) NOT NULL,
            roll_no VARCHAR(20) NOT NULL UNIQUE,
            hostel VARCHAR(30) NOT NULL,
            phone VARCHAR(15)
        );

        CREATE TABLE mess_plans (
            plan_id INTEGER PRIMARY KEY,
            plan_name VARCHAR(40) NOT NULL UNIQUE,
            meals_per_day INTEGER NOT NULL CHECK (meals_per_day BETWEEN 1 AND 3),
            monthly_fee DECIMAL(10, 2) NOT NULL CHECK (monthly_fee > 0)
        );

        CREATE TABLE subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            student_id INTEGER NOT NULL,
            plan_id INTEGER NOT NULL,
            start_date DATE NOT NULL,
            end_date DATE,
            status VARCHAR(10) NOT NULL CHECK (status IN ('active', 'paused', 'ended')),
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            FOREIGN KEY (plan_id) REFERENCES mess_plans(plan_id)
        );

        CREATE TABLE menu_items (
            item_id INTEGER PRIMARY KEY,
            item_name VARCHAR(50) NOT NULL UNIQUE,
            category VARCHAR(20) NOT NULL CHECK (category IN ('breakfast', 'lunch', 'dinner', 'snack')),
            is_veg INTEGER NOT NULL CHECK (is_veg IN (0, 1))
        );

        CREATE TABLE daily_menu (
            menu_id INTEGER PRIMARY KEY,
            menu_date DATE NOT NULL,
            meal_type VARCHAR(20) NOT NULL CHECK (meal_type IN ('breakfast', 'lunch', 'dinner')),
            item_id INTEGER NOT NULL,
            FOREIGN KEY (item_id) REFERENCES menu_items(item_id)
        );

        CREATE TABLE meal_attendance (
            attendance_id INTEGER PRIMARY KEY,
            student_id INTEGER NOT NULL,
            meal_date DATE NOT NULL,
            meal_type VARCHAR(20) NOT NULL CHECK (meal_type IN ('breakfast', 'lunch', 'dinner')),
            attended INTEGER NOT NULL CHECK (attended IN (0, 1)),
            UNIQUE (student_id, meal_date, meal_type),
            FOREIGN KEY (student_id) REFERENCES students(student_id)
        );

        CREATE TABLE payments (
            payment_id INTEGER PRIMARY KEY,
            student_id INTEGER NOT NULL,
            amount DECIMAL(10, 2) NOT NULL CHECK (amount > 0),
            payment_date DATE NOT NULL,
            method VARCHAR(20) NOT NULL CHECK (method IN ('upi', 'cash', 'card')),
            FOREIGN KEY (student_id) REFERENCES students(student_id)
        );

        CREATE TABLE inventory (
            item_id INTEGER PRIMARY KEY,
            item_name VARCHAR(50) NOT NULL UNIQUE,
            quantity DECIMAL(10, 2) NOT NULL CHECK (quantity >= 0),
            unit VARCHAR(10) NOT NULL,
            reorder_level DECIMAL(10, 2) NOT NULL CHECK (reorder_level >= 0)
        );

        CREATE TABLE expenses (
            expense_id INTEGER PRIMARY KEY,
            expense_date DATE NOT NULL,
            category VARCHAR(30) NOT NULL,
            amount DECIMAL(10, 2) NOT NULL CHECK (amount > 0),
            note VARCHAR(100)
        );
        """
    )

    students = [
        (1, "Asha Verma", "CSE2101", "Ganga", "9000000001"),
        (2, "Ravi Kumar", "ECE2108", "Yamuna", "9000000002"),
        (3, "Meera Shah", "CSE2114", "Ganga", "9000000003"),
        (4, "Kabir Singh", "ME2103", "Narmada", "9000000004"),
        (5, "Neha Iyer", "IT2111", "Yamuna", "9000000005"),
        (6, "Arjun Patel", "CSE2202", "Ganga", "9000000006"),
        (7, "Sara Khan", "ECE2207", "Narmada", "9000000007"),
        (8, "Vikram Rao", "ME2210", "Yamuna", "9000000008"),
        (9, "Pooja Nair", "IT2204", "Ganga", "9000000009"),
        (10, "Rohit Jain", "CSE2301", "Narmada", "9000000010"),
    ]
    connection.executemany(
        "INSERT INTO students VALUES (?, ?, ?, ?, ?)", students
    )

    connection.executemany(
        "INSERT INTO mess_plans VALUES (?, ?, ?, ?)",
        [
            (1, "Full Board", 3, 3500),
            (2, "Lunch and Dinner", 2, 2600),
            (3, "Dinner Only", 1, 1500),
        ],
    )

    connection.executemany(
        "INSERT INTO subscriptions VALUES (?, ?, ?, ?, ?, ?)",
        [
            (1, 1, 1, "2026-12-01", None, "active"),
            (2, 2, 2, "2026-12-01", None, "active"),
            (3, 3, 1, "2026-12-01", None, "active"),
            (4, 4, 3, "2026-12-01", None, "active"),
            (5, 5, 2, "2026-12-01", None, "paused"),
            (6, 6, 1, "2026-12-01", None, "active"),
            (7, 7, 2, "2026-12-01", None, "active"),
            (8, 8, 1, "2026-11-01", "2026-11-30", "ended"),
            (9, 9, 1, "2026-12-01", None, "active"),
        ],
    )

    connection.executemany(
        "INSERT INTO menu_items VALUES (?, ?, ?, ?)",
        [
            (1, "Poha", "breakfast", 1),
            (2, "Idli Sambar", "breakfast", 1),
            (3, "Dal Rice", "lunch", 1),
            (4, "Rajma Chawal", "lunch", 1),
            (5, "Paneer Butter Masala", "dinner", 1),
            (6, "Egg Curry", "dinner", 0),
            (7, "Chapati", "dinner", 1),
            (8, "Samosa", "snack", 1),
        ],
    )

    menu_rows = []
    menu_id = 1
    menus = {
        "2026-12-19": [("breakfast", 1), ("lunch", 3), ("dinner", 5), ("dinner", 7)],
        "2026-12-20": [("breakfast", 2), ("lunch", 4), ("dinner", 6), ("dinner", 7)],
        "2026-12-21": [("breakfast", 1), ("lunch", 3), ("dinner", 5), ("dinner", 7)],
    }
    for menu_date, items in menus.items():
        for meal_type, item_id in items:
            menu_rows.append((menu_id, menu_date, meal_type, item_id))
            menu_id += 1
    connection.executemany("INSERT INTO daily_menu VALUES (?, ?, ?, ?)", menu_rows)

    attendance_rows = []
    attendance_id = 1
    # Students 1-9 have meal records. Student 6 skips often. Student 10 has no mess plan.
    skip_map = {
        6: {("2026-12-19", "breakfast"), ("2026-12-19", "lunch"), ("2026-12-20", "dinner"),
            ("2026-12-21", "breakfast"), ("2026-12-21", "dinner")},
        4: {("2026-12-20", "dinner")},
        2: {("2026-12-19", "lunch")},
    }
    for student_id in range(1, 10):
        for meal_date in ("2026-12-19", "2026-12-20", "2026-12-21"):
            for meal_type in ("breakfast", "lunch", "dinner"):
                attended = 0 if (meal_date, meal_type) in skip_map.get(student_id, set()) else 1
                attendance_rows.append(
                    (attendance_id, student_id, meal_date, meal_type, attended)
                )
                attendance_id += 1
    connection.executemany(
        "INSERT INTO meal_attendance VALUES (?, ?, ?, ?, ?)", attendance_rows
    )

    connection.executemany(
        "INSERT INTO payments VALUES (?, ?, ?, ?, ?)",
        [
            (1, 1, 3500, "2026-12-02", "upi"),
            (2, 2, 2600, "2026-12-03", "upi"),
            (3, 3, 2000, "2026-12-04", "card"),
            (4, 4, 1500, "2026-12-02", "cash"),
            (5, 6, 3500, "2026-12-05", "upi"),
            (6, 7, 1000, "2026-12-06", "cash"),
            (7, 9, 3500, "2026-12-01", "upi"),
        ],
    )

    connection.executemany(
        "INSERT INTO inventory VALUES (?, ?, ?, ?, ?)",
        [
            (1, "Rice", 80, "kg", 25),
            (2, "Wheat Flour", 18, "kg", 20),
            (3, "Toor Dal", 12, "kg", 15),
            (4, "Cooking Oil", 30, "L", 10),
            (5, "Milk", 8, "L", 12),
        ],
    )

    connection.executemany(
        "INSERT INTO expenses VALUES (?, ?, ?, ?, ?)",
        [
            (1, "2026-12-03", "groceries", 18000, "Weekly vegetables and grains"),
            (2, "2026-12-10", "groceries", 16500, "Second grocery run"),
            (3, "2026-12-05", "gas", 4200, "Commercial cylinders"),
            (4, "2026-12-15", "staff", 22000, "Cook and helper wages"),
            (5, "2026-12-18", "maintenance", 3500, "Chimney cleaning"),
        ],
    )
    connection.commit()


QUERIES = [
    (
        "1. Active subscribers with plan details",
        """
        SELECT s.name, s.hostel, p.plan_name, p.monthly_fee, sub.start_date
        FROM subscriptions sub
        JOIN students s ON s.student_id = sub.student_id
        JOIN mess_plans p ON p.plan_id = sub.plan_id
        WHERE sub.status = 'active'
        ORDER BY s.name
        """,
    ),
    (
        "2. Students without an active subscription",
        """
        SELECT s.student_id, s.name, s.hostel
        FROM students s
        LEFT JOIN subscriptions sub
            ON sub.student_id = s.student_id AND sub.status = 'active'
        WHERE sub.subscription_id IS NULL
        ORDER BY s.student_id
        """,
    ),
    (
        "3. Menu for 2026-12-20",
        """
        SELECT dm.meal_type, mi.item_name, mi.is_veg
        FROM daily_menu dm
        JOIN menu_items mi ON mi.item_id = dm.item_id
        WHERE dm.menu_date = '2026-12-20'
        ORDER BY dm.meal_type, mi.item_name
        """,
    ),
    (
        "4. Attendance count by meal type on 2026-12-20",
        """
        SELECT meal_type, SUM(attended) AS present_count
        FROM meal_attendance
        WHERE meal_date = '2026-12-20'
        GROUP BY meal_type
        """,
    ),
    (
        "5. Students with attendance below 70%",
        """
        SELECT s.name,
               ROUND(100.0 * SUM(a.attended) / COUNT(*), 1) AS attendance_percent
        FROM meal_attendance a
        JOIN students s ON s.student_id = a.student_id
        GROUP BY s.student_id, s.name
        HAVING attendance_percent < 70
        ORDER BY attendance_percent
        """,
    ),
    (
        "6. Total payments collected in December 2026",
        """
        SELECT SUM(amount) AS december_collections
        FROM payments
        WHERE payment_date BETWEEN '2026-12-01' AND '2026-12-31'
        """,
    ),
    (
        "7. Outstanding dues for active subscribers",
        """
        SELECT s.name,
               p.monthly_fee,
               COALESCE(SUM(pay.amount), 0) AS paid,
               p.monthly_fee - COALESCE(SUM(pay.amount), 0) AS due
        FROM subscriptions sub
        JOIN students s ON s.student_id = sub.student_id
        JOIN mess_plans p ON p.plan_id = sub.plan_id
        LEFT JOIN payments pay
            ON pay.student_id = s.student_id
           AND pay.payment_date BETWEEN '2026-12-01' AND '2026-12-31'
        WHERE sub.status = 'active'
        GROUP BY s.student_id, s.name, p.monthly_fee
        HAVING due > 0
        ORDER BY due DESC
        """,
    ),
    (
        "8. Inventory items below reorder level",
        """
        SELECT item_name, quantity, unit, reorder_level
        FROM inventory
        WHERE quantity < reorder_level
        """,
    ),
    (
        "9. December expenses by category",
        """
        SELECT category, SUM(amount) AS total_expense
        FROM expenses
        WHERE expense_date BETWEEN '2026-12-01' AND '2026-12-31'
        GROUP BY category
        ORDER BY total_expense DESC
        """,
    ),
    (
        "10. Most frequently served menu item",
        """
        SELECT mi.item_name, COUNT(*) AS times_served
        FROM daily_menu dm
        JOIN menu_items mi ON mi.item_id = dm.item_id
        GROUP BY mi.item_id, mi.item_name
        ORDER BY times_served DESC
        LIMIT 1
        """,
    ),
    (
        "11. Hostel-wise active subscriber count",
        """
        SELECT s.hostel, COUNT(*) AS active_subscribers
        FROM subscriptions sub
        JOIN students s ON s.student_id = sub.student_id
        WHERE sub.status = 'active'
        GROUP BY s.hostel
        ORDER BY active_subscribers DESC
        """,
    ),
    (
        "12. December revenue versus expenses",
        """
        SELECT
            (SELECT COALESCE(SUM(amount), 0) FROM payments
             WHERE payment_date BETWEEN '2026-12-01' AND '2026-12-31') AS revenue,
            (SELECT COALESCE(SUM(amount), 0) FROM expenses
             WHERE expense_date BETWEEN '2026-12-01' AND '2026-12-31') AS expenses
        """,
    ),
    (
        "13. Students who skipped dinner on 2026-12-20",
        """
        SELECT s.name, s.hostel
        FROM meal_attendance a
        JOIN students s ON s.student_id = a.student_id
        WHERE a.meal_date = '2026-12-20'
          AND a.meal_type = 'dinner'
          AND a.attended = 0
        """,
    ),
    (
        "14. Subscriber count per plan",
        """
        SELECT p.plan_name, COUNT(*) AS subscribers
        FROM subscriptions sub
        JOIN mess_plans p ON p.plan_id = sub.plan_id
        WHERE sub.status = 'active'
        GROUP BY p.plan_id, p.plan_name
        """,
    ),
    (
        "15. Top 5 students by meals attended",
        """
        SELECT s.name, SUM(a.attended) AS meals_attended
        FROM meal_attendance a
        JOIN students s ON s.student_id = a.student_id
        GROUP BY s.student_id, s.name
        ORDER BY meals_attended DESC
        LIMIT 5
        """,
    ),
]


OPTIMIZED_QUERIES = [
    (
        "Attendance on one date",
        "SELECT * FROM meal_attendance WHERE meal_date = '2026-12-20'",
    ),
    (
        "Active subscriptions",
        "SELECT * FROM subscriptions WHERE status = 'active'",
    ),
    (
        "Payments for one student in December",
        """
        SELECT * FROM payments
        WHERE student_id = 3 AND payment_date BETWEEN '2026-12-01' AND '2026-12-31'
        """,
    ),
]


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)

    print("Mess Management System")
    print("Students:", connection.execute("SELECT COUNT(*) FROM students").fetchone()[0])

    for title, sql in QUERIES:
        print_result(title, connection.execute(sql))

    print("\nQuery optimization: plans BEFORE indexes")
    for title, sql in OPTIMIZED_QUERIES:
        print_plan(connection, title, sql)

    connection.execute(
        "CREATE INDEX idx_attendance_meal_date ON meal_attendance(meal_date)"
    )
    connection.execute(
        "CREATE INDEX idx_subscriptions_status_student ON subscriptions(status, student_id)"
    )
    connection.execute(
        "CREATE INDEX idx_payments_student_date ON payments(student_id, payment_date)"
    )
    connection.commit()

    print("\nQuery optimization: plans AFTER indexes")
    for title, sql in OPTIMIZED_QUERIES:
        print_plan(connection, title, sql)

    connection.close()


if __name__ == "__main__":
    main()
