-- Assessment 6: Transactions and Safety
-- SQLite starts a transaction with BEGIN and ends it with COMMIT or ROLLBACK.

DROP TABLE IF EXISTS accounts;

CREATE TABLE accounts (
    account_id INTEGER PRIMARY KEY,
    owner VARCHAR(50) NOT NULL,
    balance DECIMAL(12, 2) NOT NULL CHECK (balance >= 0)
);

INSERT INTO accounts (account_id, owner, balance) VALUES
    (1, 'Asha Verma', 5000.00),
    (2, 'Ravi Kumar', 3000.00);

-- Demonstrate ROLLBACK: insert a row, then undo it.
BEGIN;
INSERT INTO accounts (account_id, owner, balance) VALUES (3, 'Temp User', 100.00);
ROLLBACK;

-- Demonstrate COMMIT: insert a valid account and keep it.
BEGIN;
INSERT INTO accounts (account_id, owner, balance) VALUES (3, 'Meera Shah', 1500.00);
COMMIT;

-- Atomic transfer: both updates succeed together.
BEGIN;
UPDATE accounts SET balance = balance - 500 WHERE account_id = 1;
UPDATE accounts SET balance = balance + 500 WHERE account_id = 2;
COMMIT;

-- Failed transfer: not enough money, so roll back both sides.
BEGIN;
UPDATE accounts SET balance = balance - 100000 WHERE account_id = 1;
UPDATE accounts SET balance = balance + 100000 WHERE account_id = 2;
ROLLBACK;

SELECT * FROM accounts;
