-- Assessment 8: Query Optimization
-- SQLite uses EXPLAIN QUERY PLAN instead of MySQL-style EXPLAIN.

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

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

-- Sample rows are inserted by run.py so the table is large enough
-- for the query planner to prefer an index.

-- Query we want to speed up:
-- SELECT * FROM orders WHERE customer_id = 7;

-- Plan BEFORE the index (full table scan):
EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 7;

-- Create an index on the filtered column.
CREATE INDEX idx_orders_customer_id ON orders(customer_id);

-- Plan AFTER the index (index lookup):
EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 7;

-- Slow join: orders joined to customers without a helpful index on orders.customer_id
-- (drop the index first if you want to compare again).
EXPLAIN QUERY PLAN
SELECT c.name, o.order_id, o.amount
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
WHERE c.city = 'Pune';

-- After indexing orders(customer_id), the join can look up matching orders
-- instead of scanning the whole orders table for every customer.
EXPLAIN QUERY PLAN
SELECT c.name, o.order_id, o.amount
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
WHERE c.city = 'Pune';

-- When an index should NOT be used:
-- 1. The table is tiny. A scan is cheaper than maintaining an extra index.
-- 2. The query returns most rows. The planner may ignore the index anyway.
-- 3. The column is updated often. Every write also updates the index.
-- 4. The filter wraps the column in a function, e.g. WHERE LOWER(city) = 'pune'.
--    A normal index on city cannot be used for that expression.
-- 5. Selectivity is poor, for example a boolean flag that is true for 90% of rows.
