# Assessment 5 — Constraints and Schema Design

Design `users` and `orders` with keys and checks, add an index, and expose a summary view.

## What this covers

- `users` with a primary key, unique `email`, and `NOT NULL` `password`
- `orders` with a foreign key to `users`
- Index on `users(email)`
- View `user_order_summary`
- Python catches duplicate email, missing password, and foreign key errors

## Run

```bash
python3 sql-with-python/05-constraints-and-schema-design/run.py
```
