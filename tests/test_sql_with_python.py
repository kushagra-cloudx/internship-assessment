"""Run every SQL assessment script and check that key results appear."""

import subprocess
import sys

import pytest

from helpers import ROOT

SQL_SCRIPTS = [
    ("sql-with-python/01-sql-basics/run.py", ["Top 3 scorers", "Sara Khan"]),
    ("sql-with-python/02-functions-and-aggregation/run.py", ["total_students", "CSE"]),
    ("sql-with-python/03-joins/run.py", ["Leela Nair", "Engineering"]),
    ("sql-with-python/04-subqueries/run.py", ["Amit", "Farhan Ali"]),
    (
        "sql-with-python/05-constraints-and-schema-design/run.py",
        ["user_order_summary", "Duplicate email", "Foreign key violation"],
    ),
    (
        "sql-with-python/06-transactions-and-safety/run.py",
        ["ROLLBACK", "COMMIT", "Insufficient funds"],
    ),
    (
        "sql-with-python/07-ecommerce-case-study/run.py",
        ["never ordered", "Phone", "Mumbai"],
    ),
    (
        "sql-with-python/08-query-optimization/run.py",
        ["BEFORE index", "AFTER index", "index should NOT be used"],
    ),
    (
        "sql-with-python/09-sql-coding-test/run.py",
        ["Nth highest salary", "common to staff_a", "Continuous duplicate"],
    ),
    (
        "sql-with-python/10-final-mess-management/run.py",
        ["Active subscribers", "Outstanding dues", "AFTER indexes"],
    ),
]


@pytest.mark.parametrize("script, expected_bits", SQL_SCRIPTS)
def test_sql_script_runs(script, expected_bits):
    result = subprocess.run(
        [sys.executable, str(ROOT / script)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    output = result.stdout
    for bit in expected_bits:
        assert bit in output, f"{bit!r} missing from {script}\n{output}"


def test_sql_files_exist():
    folders = [
        "01-sql-basics",
        "02-functions-and-aggregation",
        "03-joins",
        "04-subqueries",
        "05-constraints-and-schema-design",
        "06-transactions-and-safety",
        "07-ecommerce-case-study",
        "08-query-optimization",
        "09-sql-coding-test",
        "10-final-mess-management",
    ]
    for folder in folders:
        path = ROOT / "sql-with-python" / folder
        assert (path / "run.py").exists()
        assert (path / "README.md").exists()
        sql_files = list(path.glob("*.sql"))
        assert sql_files, f"No .sql file in {folder}"
