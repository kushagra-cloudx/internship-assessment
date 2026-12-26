"""Assessment 6: COMMIT, ROLLBACK, and atomic transfers."""

import sqlite3


def print_accounts(connection, title):
    print(f"\n{title}")
    print("account_id | owner | balance")
    print("-" * 40)
    for row in connection.execute("SELECT account_id, owner, balance FROM accounts"):
        print(" | ".join(str(value) for value in row))


def setup(connection):
    connection.execute(
        """
        CREATE TABLE accounts (
            account_id INTEGER PRIMARY KEY,
            owner VARCHAR(50) NOT NULL,
            balance DECIMAL(12, 2) NOT NULL CHECK (balance >= 0)
        )
        """
    )
    connection.executemany(
        "INSERT INTO accounts (account_id, owner, balance) VALUES (?, ?, ?)",
        [(1, "Asha Verma", 5000.00), (2, "Ravi Kumar", 3000.00)],
    )
    connection.commit()


def transfer(connection, from_id, to_id, amount):
    """Move money in one transaction. Roll back if either side fails."""
    try:
        connection.execute("BEGIN")
        from_balance = connection.execute(
            "SELECT balance FROM accounts WHERE account_id = ?", (from_id,)
        ).fetchone()[0]
        if from_balance < amount:
            raise ValueError("Insufficient funds")
        connection.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_id = ?",
            (amount, from_id),
        )
        connection.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_id = ?",
            (amount, to_id),
        )
        connection.commit()
        return "committed"
    except Exception as error:
        connection.rollback()
        return f"rolled back ({error})"


def main():
    connection = sqlite3.connect(":memory:")
    setup(connection)
    print_accounts(connection, "Starting balances")

    connection.execute("BEGIN")
    connection.execute(
        "INSERT INTO accounts (account_id, owner, balance) VALUES (3, 'Temp User', 100)"
    )
    connection.rollback()
    print_accounts(connection, "After INSERT + ROLLBACK (temp user should be gone)")

    connection.execute("BEGIN")
    connection.execute(
        "INSERT INTO accounts (account_id, owner, balance) VALUES (3, 'Meera Shah', 1500)"
    )
    connection.commit()
    print_accounts(connection, "After INSERT + COMMIT (Meera should appear)")

    result = transfer(connection, 1, 2, 500)
    print(f"\nSuccessful transfer of 500 from Asha to Ravi: {result}")
    print_accounts(connection, "Balances after successful transfer")

    result = transfer(connection, 1, 2, 100000)
    print(f"\nFailed transfer of 100000 from Asha to Ravi: {result}")
    print_accounts(connection, "Balances after failed transfer (unchanged)")

    connection.close()


if __name__ == "__main__":
    main()
