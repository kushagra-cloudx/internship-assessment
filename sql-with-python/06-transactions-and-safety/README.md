# Assessment 6 — Transactions and Safety

Use an `accounts` table to show `BEGIN`, `ROLLBACK`, `COMMIT`, and an atomic money transfer.

## What the script does

1. Insert a row and roll it back
2. Insert a valid account and commit it
3. Transfer money successfully and commit
4. Try a transfer with insufficient funds and roll back

## Run

```bash
python3 sql-with-python/06-transactions-and-safety/run.py
```
