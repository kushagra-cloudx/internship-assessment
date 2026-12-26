# Skyttus Internship Assessments

This repository contains all 23 Skyttus internship assessments: 13 Python basics and 10 SQL with Python. Each folder is self-contained, with a short README, runnable code, and (for SQL) a `.sql` file plus a `sqlite3` script.

## Setup

```bash
python3 -m pip install -r requirements.txt
```

Python 3.10+ is enough. The SQL scripts use the standard library only (`sqlite3`).

## Run the tests

```bash
python3 -m pytest -q
```

## Part 1: Python Basic

| # | Folder | Topic |
|---|--------|--------|
| 1 | [python-basic/01-loops](python-basic/01-loops/) | Loops |
| 2 | [python-basic/02-modules-and-libraries](python-basic/02-modules-and-libraries/) | Modules and libraries |
| 3 | [python-basic/03-oop-advanced](python-basic/03-oop-advanced/) | OOP advanced |
| 4 | [python-basic/04-oop-basics](python-basic/04-oop-basics/) | OOP basics |
| 5 | [python-basic/05-error-handling](python-basic/05-error-handling/) | Error handling |
| 6 | [python-basic/06-file-handling](python-basic/06-file-handling/) | File handling |
| 7 | [python-basic/07-functions](python-basic/07-functions/) | Functions |
| 8 | [python-basic/08-conditional-statements](python-basic/08-conditional-statements/) | Conditional statements |
| 9 | [python-basic/09-data-structures](python-basic/09-data-structures/) | Data structures |
| 10 | [python-basic/10-string-handling](python-basic/10-string-handling/) | String and list handling |
| 11 | [python-basic/11-operators-and-expressions](python-basic/11-operators-and-expressions/) | Operators and expressions |
| 12 | [python-basic/12-setup-and-basics](python-basic/12-setup-and-basics/) | Setup and basics |
| 13 | [python-basic/13-final-assessment](python-basic/13-final-assessment/) | Final assessment (To-Do CLI + Bank) |

Run any Python assessment from the repo root, for example:

```bash
python3 python-basic/01-loops/loops.py
```

## Part 2: SQL with Python

| # | Folder | Topic |
|---|--------|--------|
| 14 | [sql-with-python/01-sql-basics](sql-with-python/01-sql-basics/) | SQL basics |
| 15 | [sql-with-python/02-functions-and-aggregation](sql-with-python/02-functions-and-aggregation/) | Functions and aggregation |
| 16 | [sql-with-python/03-joins](sql-with-python/03-joins/) | Joins |
| 17 | [sql-with-python/04-subqueries](sql-with-python/04-subqueries/) | Subqueries |
| 18 | [sql-with-python/05-constraints-and-schema-design](sql-with-python/05-constraints-and-schema-design/) | Constraints and schema design |
| 19 | [sql-with-python/06-transactions-and-safety](sql-with-python/06-transactions-and-safety/) | Transactions and safety |
| 20 | [sql-with-python/07-ecommerce-case-study](sql-with-python/07-ecommerce-case-study/) | E-commerce case study |
| 21 | [sql-with-python/08-query-optimization](sql-with-python/08-query-optimization/) | Query optimization |
| 22 | [sql-with-python/09-sql-coding-test](sql-with-python/09-sql-coding-test/) | SQL coding test |
| 23 | [sql-with-python/10-final-mess-management](sql-with-python/10-final-mess-management/) | Mess management system |

Each SQL folder has a commented `.sql` file and a `run.py` that builds an in-memory SQLite database, inserts sample data, runs every query, and prints the results:

```bash
python3 sql-with-python/01-sql-basics/run.py
```

## Layout

```
python-basic/          # assessments 1–13
sql-with-python/       # assessments 14–23
tests/                 # pytest suite for all 23 assessments
```
