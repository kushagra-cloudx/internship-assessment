"""Simple to-do list with JSON persistence."""

import json
import os
from datetime import datetime


VALID_PRIORITIES = ("low", "medium", "high")
VALID_STATUSES = ("pending", "done")


class TodoList:
    def __init__(self, path):
        self.path = path
        self.tasks = []
        self.next_id = 1
        self.load()

    def load(self):
        if not os.path.exists(self.path):
            self.tasks = []
            self.next_id = 1
            return
        with open(self.path, encoding="utf-8") as file:
            data = json.load(file)
        self.tasks = data.get("tasks", [])
        self.next_id = data.get("next_id", 1)

    def save(self):
        folder = os.path.dirname(self.path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump({"next_id": self.next_id, "tasks": self.tasks}, file, indent=2)

    def add(self, title, priority="medium"):
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        priority = priority.strip().lower()
        if priority not in VALID_PRIORITIES:
            raise ValueError("Priority must be low, medium, or high")
        task = {
            "id": self.next_id,
            "title": title,
            "priority": priority,
            "status": "pending",
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }
        self.tasks.append(task)
        self.next_id += 1
        self.save()
        return task

    def list_tasks(self, status=None, priority=None):
        results = self.tasks
        if status:
            status = status.strip().lower()
            if status not in VALID_STATUSES:
                raise ValueError("Status must be pending or done")
            results = [task for task in results if task["status"] == status]
        if priority:
            priority = priority.strip().lower()
            if priority not in VALID_PRIORITIES:
                raise ValueError("Priority must be low, medium, or high")
            results = [task for task in results if task["priority"] == priority]
        return results

    def _find(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        raise ValueError(f"No task with id {task_id}")

    def mark_complete(self, task_id):
        task = self._find(task_id)
        task["status"] = "done"
        self.save()
        return task

    def edit(self, task_id, title=None, priority=None):
        task = self._find(task_id)
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            task["title"] = title
        if priority is not None:
            priority = priority.strip().lower()
            if priority not in VALID_PRIORITIES:
                raise ValueError("Priority must be low, medium, or high")
            task["priority"] = priority
        self.save()
        return task

    def delete(self, task_id):
        task = self._find(task_id)
        self.tasks.remove(task)
        self.save()
        return task


def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        print(
            f"[{task['id']}] {task['title']} "
            f"| {task['priority']} | {task['status']}"
        )


def ask_int(prompt):
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        raise ValueError("Please enter a number")


def run_menu(todo):
    menu = """
To-Do List
1. Add task
2. List all tasks
3. Filter tasks
4. Mark complete
5. Edit task
6. Delete task
7. Quit
"""
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                title = input("Title: ")
                priority = input("Priority (low/medium/high) [medium]: ").strip() or "medium"
                task = todo.add(title, priority)
                print(f"Added task {task['id']}")
            elif choice == "2":
                print_tasks(todo.list_tasks())
            elif choice == "3":
                status = input("Status (pending/done, blank for any): ").strip() or None
                priority = input("Priority (low/medium/high, blank for any): ").strip() or None
                print_tasks(todo.list_tasks(status=status, priority=priority))
            elif choice == "4":
                task_id = ask_int("Task id: ")
                todo.mark_complete(task_id)
                print("Marked complete.")
            elif choice == "5":
                task_id = ask_int("Task id: ")
                title = input("New title (blank to keep): ").strip() or None
                priority = input("New priority (blank to keep): ").strip() or None
                todo.edit(task_id, title=title, priority=priority)
                print("Task updated.")
            elif choice == "6":
                task_id = ask_int("Task id: ")
                todo.delete(task_id)
                print("Task deleted.")
            elif choice == "7":
                print("Goodbye.")
                break
            else:
                print("Please choose a number from 1 to 7.")
        except ValueError as error:
            print(f"Error: {error}")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    todo = TodoList(os.path.join(here, "tasks.json"))
    run_menu(todo)


if __name__ == "__main__":
    main()
