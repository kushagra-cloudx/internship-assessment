-- Assessment 10: Mess Management System
-- Normalized hostel mess schema with constraints, sample data, and business queries.

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS meal_attendance;
DROP TABLE IF EXISTS daily_menu;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS subscriptions;
DROP TABLE IF EXISTS expenses;
DROP TABLE IF EXISTS inventory;
DROP TABLE IF EXISTS menu_items;
DROP TABLE IF EXISTS mess_plans;
DROP TABLE IF EXISTS students;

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

-- Sample data is loaded by run.py so the same rows are used by the Python demo.

-- 1. Active subscribers with plan details
SELECT s.name, s.hostel, p.plan_name, p.monthly_fee, sub.start_date
FROM subscriptions sub
JOIN students s ON s.student_id = sub.student_id
JOIN mess_plans p ON p.plan_id = sub.plan_id
WHERE sub.status = 'active';

-- 2. Students without an active subscription
SELECT s.student_id, s.name, s.hostel
FROM students s
LEFT JOIN subscriptions sub
    ON sub.student_id = s.student_id AND sub.status = 'active'
WHERE sub.subscription_id IS NULL;

-- 3. Menu for 2026-12-20
SELECT dm.meal_type, mi.item_name, mi.is_veg
FROM daily_menu dm
JOIN menu_items mi ON mi.item_id = dm.item_id
WHERE dm.menu_date = '2026-12-20'
ORDER BY dm.meal_type, mi.item_name;

-- 4. Attendance count by meal type on 2026-12-20
SELECT meal_type, SUM(attended) AS present_count
FROM meal_attendance
WHERE meal_date = '2026-12-20'
GROUP BY meal_type;

-- 5. Students with attendance below 70%
SELECT s.name,
       ROUND(100.0 * SUM(a.attended) / COUNT(*), 1) AS attendance_percent
FROM meal_attendance a
JOIN students s ON s.student_id = a.student_id
GROUP BY s.student_id, s.name
HAVING attendance_percent < 70
ORDER BY attendance_percent;

-- 6. Total payments collected in December 2026
SELECT SUM(amount) AS december_collections
FROM payments
WHERE payment_date BETWEEN '2026-12-01' AND '2026-12-31';

-- 7. Outstanding dues for active subscribers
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
HAVING due > 0;

-- 8. Inventory items below reorder level
SELECT item_name, quantity, unit, reorder_level
FROM inventory
WHERE quantity < reorder_level;

-- 9. December expenses by category
SELECT category, SUM(amount) AS total_expense
FROM expenses
WHERE expense_date BETWEEN '2026-12-01' AND '2026-12-31'
GROUP BY category
ORDER BY total_expense DESC;

-- 10. Most frequently served menu item
SELECT mi.item_name, COUNT(*) AS times_served
FROM daily_menu dm
JOIN menu_items mi ON mi.item_id = dm.item_id
GROUP BY mi.item_id, mi.item_name
ORDER BY times_served DESC
LIMIT 1;

-- 11. Hostel-wise active subscriber count
SELECT s.hostel, COUNT(*) AS active_subscribers
FROM subscriptions sub
JOIN students s ON s.student_id = sub.student_id
WHERE sub.status = 'active'
GROUP BY s.hostel
ORDER BY active_subscribers DESC;

-- 12. December revenue versus expenses
SELECT
    (SELECT COALESCE(SUM(amount), 0) FROM payments
     WHERE payment_date BETWEEN '2026-12-01' AND '2026-12-31') AS revenue,
    (SELECT COALESCE(SUM(amount), 0) FROM expenses
     WHERE expense_date BETWEEN '2026-12-01' AND '2026-12-31') AS expenses;

-- 13. Students who skipped dinner on 2026-12-20
SELECT s.name, s.hostel
FROM meal_attendance a
JOIN students s ON s.student_id = a.student_id
WHERE a.meal_date = '2026-12-20'
  AND a.meal_type = 'dinner'
  AND a.attended = 0;

-- 14. Subscriber count per plan
SELECT p.plan_name, COUNT(*) AS subscribers
FROM subscriptions sub
JOIN mess_plans p ON p.plan_id = sub.plan_id
WHERE sub.status = 'active'
GROUP BY p.plan_id, p.plan_name;

-- 15. Top 5 students by meals attended
SELECT s.name, SUM(a.attended) AS meals_attended
FROM meal_attendance a
JOIN students s ON s.student_id = a.student_id
GROUP BY s.student_id, s.name
ORDER BY meals_attended DESC
LIMIT 5;

-- Optimization: indexes used by the attendance, subscription, and payment queries.
-- Compare EXPLAIN QUERY PLAN before and after these indexes in run.py.
CREATE INDEX idx_attendance_meal_date ON meal_attendance(meal_date);
CREATE INDEX idx_subscriptions_status_student ON subscriptions(status, student_id);
CREATE INDEX idx_payments_student_date ON payments(student_id, payment_date);
