-- Assessment 5: Constraints and Schema Design

DROP VIEW IF EXISTS user_order_summary;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS users;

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

-- Index on users(email) speeds up lookups by email.
CREATE INDEX idx_users_email ON users(email);

INSERT INTO users (user_id, name, email, password) VALUES
    (1, 'Asha Verma', 'asha@example.com', 'hashed-pass-1'),
    (2, 'Ravi Kumar', 'ravi@example.com', 'hashed-pass-2'),
    (3, 'Meera Shah', 'meera@example.com', 'hashed-pass-3');

INSERT INTO orders (order_id, user_id, amount, order_date) VALUES
    (1, 1, 1200.00, '2026-01-10'),
    (2, 1, 800.50, '2026-02-02'),
    (3, 2, 450.00, '2026-02-14');

-- View: one row per user with order count and total spend.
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

SELECT * FROM user_order_summary;
