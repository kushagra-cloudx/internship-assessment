# Assessment 9 — SQL Coding Test

Five common interview-style SQL problems, with a Python runner.

## Problems

1. Nth highest salary (the helper accepts any `n`)
2. Remove duplicate records
3. Records common to two tables
4. Employees hired in the last 6 months
5. Continuous duplicate values using `LAG()`

Hire dates in the sample data include both recent and older rows. The "last 6 months" query uses SQLite's `date('now', '-6 months')`.

## Run

```bash
python3 sql-with-python/09-sql-coding-test/run.py
```
