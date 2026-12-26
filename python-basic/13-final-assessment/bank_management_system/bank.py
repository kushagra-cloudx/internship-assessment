"""Simple bank management system with JSON persistence."""

import json
import os
from datetime import datetime


class Bank:
    def __init__(self, path):
        self.path = path
        self.accounts = {}
        self.next_id = 1001
        self.load()

    def load(self):
        if not os.path.exists(self.path):
            self.accounts = {}
            self.next_id = 1001
            return
        with open(self.path, encoding="utf-8") as file:
            data = json.load(file)
        self.accounts = data.get("accounts", {})
        self.next_id = data.get("next_id", 1001)

    def save(self):
        folder = os.path.dirname(self.path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(
                {"next_id": self.next_id, "accounts": self.accounts},
                file,
                indent=2,
            )

    def _now(self):
        return datetime.now().isoformat(timespec="seconds")

    def _get_account(self, account_id, pin=None):
        account_id = str(account_id)
        if account_id not in self.accounts:
            raise ValueError("Account not found")
        account = self.accounts[account_id]
        if pin is not None and account["pin"] != str(pin):
            raise ValueError("Invalid PIN")
        return account

    def _record(self, account, kind, amount, note=""):
        account["history"].append(
            {
                "time": self._now(),
                "type": kind,
                "amount": amount,
                "balance": account["balance"],
                "note": note,
            }
        )

    def create_account(self, name, pin, opening_balance=0):
        name = name.strip()
        pin = str(pin).strip()
        if not name:
            raise ValueError("Name cannot be empty")
        if not pin.isdigit() or len(pin) != 4:
            raise ValueError("PIN must be 4 digits")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")

        account_id = str(self.next_id)
        self.next_id += 1
        account = {
            "id": account_id,
            "name": name,
            "pin": pin,
            "balance": float(opening_balance),
            "history": [],
        }
        if opening_balance:
            self._record(account, "deposit", float(opening_balance), "Opening balance")
        self.accounts[account_id] = account
        self.save()
        return account_id

    def deposit(self, account_id, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        account = self._get_account(account_id)
        account["balance"] += amount
        self._record(account, "deposit", amount)
        self.save()
        return account["balance"]

    def withdraw(self, account_id, pin, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        account = self._get_account(account_id, pin)
        if amount > account["balance"]:
            raise ValueError("Insufficient balance")
        account["balance"] -= amount
        self._record(account, "withdraw", amount)
        self.save()
        return account["balance"]

    def transfer(self, from_id, pin, to_id, amount):
        if str(from_id) == str(to_id):
            raise ValueError("Cannot transfer to the same account")
        if amount <= 0:
            raise ValueError("Amount must be positive")
        source = self._get_account(from_id, pin)
        target = self._get_account(to_id)
        if amount > source["balance"]:
            raise ValueError("Insufficient balance")
        source["balance"] -= amount
        target["balance"] += amount
        self._record(source, "transfer_out", amount, f"To {target['id']}")
        self._record(target, "transfer_in", amount, f"From {source['id']}")
        self.save()
        return source["balance"]

    def view_balance(self, account_id, pin):
        account = self._get_account(account_id, pin)
        return account["balance"]

    def history(self, account_id, pin):
        account = self._get_account(account_id, pin)
        return list(account["history"])


def ask_float(prompt):
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        raise ValueError("Please enter a valid amount")


def run_menu(bank):
    menu = """
Bank Management System
1. Create account
2. Deposit
3. Withdraw
4. Transfer
5. View balance
6. Transaction history
7. Quit
"""
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                name = input("Name: ")
                pin = input("4-digit PIN: ")
                opening = input("Opening balance [0]: ").strip() or "0"
                account_id = bank.create_account(name, pin, float(opening))
                print(f"Account created. Your account id is {account_id}")
            elif choice == "2":
                account_id = input("Account id: ").strip()
                amount = ask_float("Amount: ")
                print("New balance:", bank.deposit(account_id, amount))
            elif choice == "3":
                account_id = input("Account id: ").strip()
                pin = input("PIN: ").strip()
                amount = ask_float("Amount: ")
                print("New balance:", bank.withdraw(account_id, pin, amount))
            elif choice == "4":
                from_id = input("From account id: ").strip()
                pin = input("PIN: ").strip()
                to_id = input("To account id: ").strip()
                amount = ask_float("Amount: ")
                print("New balance:", bank.transfer(from_id, pin, to_id, amount))
            elif choice == "5":
                account_id = input("Account id: ").strip()
                pin = input("PIN: ").strip()
                print("Balance:", bank.view_balance(account_id, pin))
            elif choice == "6":
                account_id = input("Account id: ").strip()
                pin = input("PIN: ").strip()
                history = bank.history(account_id, pin)
                if not history:
                    print("No transactions yet.")
                for entry in history:
                    print(
                        f"{entry['time']} | {entry['type']:12} | "
                        f"{entry['amount']:8} | balance {entry['balance']} | {entry['note']}"
                    )
            elif choice == "7":
                print("Goodbye.")
                break
            else:
                print("Please choose a number from 1 to 7.")
        except ValueError as error:
            print(f"Error: {error}")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    bank = Bank(os.path.join(here, "bank_data.json"))
    run_menu(bank)


if __name__ == "__main__":
    main()
