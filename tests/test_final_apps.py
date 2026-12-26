"""Tests for the two final assessment CLI apps."""

import pytest

from helpers import load_module

todo_mod = load_module(
    "python-basic/13-final-assessment/todo_cli/todo.py", "todo_cli"
)
bank_mod = load_module(
    "python-basic/13-final-assessment/bank_management_system/bank.py",
    "bank_app",
)


def test_todo_cli_flow(tmp_path):
    path = tmp_path / "tasks.json"
    todo = todo_mod.TodoList(path)

    first = todo.add("Revise loops", "high")
    second = todo.add("Write SQL notes", "low")
    assert first["id"] == 1
    assert len(todo.list_tasks()) == 2
    assert todo.list_tasks(priority="high")[0]["title"] == "Revise loops"

    todo.mark_complete(1)
    assert todo.list_tasks(status="done")[0]["id"] == 1
    assert todo.list_tasks(status="pending")[0]["id"] == 2

    todo.edit(2, title="Write SQL notes and queries", priority="medium")
    updated = todo.list_tasks(priority="medium")[0]
    assert updated["title"] == "Write SQL notes and queries"

    todo.delete(1)
    assert [task["id"] for task in todo.list_tasks()] == [2]

    reloaded = todo_mod.TodoList(path)
    assert reloaded.list_tasks()[0]["title"] == "Write SQL notes and queries"

    with pytest.raises(ValueError):
        todo.add("   ")
    with pytest.raises(ValueError):
        todo.add("Bad priority", "urgent")
    with pytest.raises(ValueError):
        todo.mark_complete(99)


def test_bank_management_flow(tmp_path):
    path = tmp_path / "bank_data.json"
    bank = bank_mod.Bank(path)

    asha = bank.create_account("Asha", "1234", 1000)
    ravi = bank.create_account("Ravi", "4321", 200)
    assert asha == "1001"
    assert ravi == "1002"

    assert bank.deposit(asha, 250) == 1250
    assert bank.withdraw(asha, "1234", 50) == 1200
    assert bank.transfer(asha, "1234", ravi, 200) == 1000
    assert bank.view_balance(ravi, "4321") == 400

    history = bank.history(asha, "1234")
    types = [entry["type"] for entry in history]
    assert "deposit" in types
    assert "withdraw" in types
    assert "transfer_out" in types

    reloaded = bank_mod.Bank(path)
    assert reloaded.view_balance(asha, "1234") == 1000

    with pytest.raises(ValueError):
        bank.create_account("No Pin", "12", 0)
    with pytest.raises(ValueError):
        bank.withdraw(asha, "0000", 10)
    with pytest.raises(ValueError):
        bank.withdraw(asha, "1234", 5000)
    with pytest.raises(ValueError):
        bank.transfer(asha, "1234", asha, 10)
