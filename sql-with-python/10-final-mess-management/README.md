# Assessment 10 — Mess Management System

A hostel mess database with students, plans, subscriptions, menus, attendance, payments, inventory, and expenses.

## ER diagram

```mermaid
erDiagram
    STUDENTS ||--o{ SUBSCRIPTIONS : has
    MESS_PLANS ||--o{ SUBSCRIPTIONS : chosen_in
    STUDENTS ||--o{ MEAL_ATTENDANCE : records
    STUDENTS ||--o{ PAYMENTS : makes
    MENU_ITEMS ||--o{ DAILY_MENU : appears_on
    STUDENTS {
        int student_id PK
        string name
        string roll_no UK
        string hostel
        string phone
    }
    MESS_PLANS {
        int plan_id PK
        string plan_name UK
        int meals_per_day
        decimal monthly_fee
    }
    SUBSCRIPTIONS {
        int subscription_id PK
        int student_id FK
        int plan_id FK
        date start_date
        date end_date
        string status
    }
    MENU_ITEMS {
        int item_id PK
        string item_name UK
        string category
        int is_veg
    }
    DAILY_MENU {
        int menu_id PK
        date menu_date
        string meal_type
        int item_id FK
    }
    MEAL_ATTENDANCE {
        int attendance_id PK
        int student_id FK
        date meal_date
        string meal_type
        int attended
    }
    PAYMENTS {
        int payment_id PK
        int student_id FK
        decimal amount
        date payment_date
        string method
    }
    INVENTORY {
        int item_id PK
        string item_name UK
        decimal quantity
        string unit
        decimal reorder_level
    }
    EXPENSES {
        int expense_id PK
        date expense_date
        string category
        decimal amount
        string note
    }
```

`inventory` and `expenses` stand on their own. They support stock and cost reports, and they are not tied to a single student.

## Business queries

1. Active subscribers with plan details
2. Students without an active subscription
3. Menu for a given day
4. Attendance count by meal type
5. Students with attendance below 70%
6. Total payments collected in a month
7. Outstanding dues for active subscribers
8. Inventory items below reorder level
9. Monthly expenses by category
10. Most frequently served menu item
11. Hostel-wise active subscriber count
12. Monthly revenue versus expenses
13. Students who skipped dinner on a given day
14. Subscriber count per plan
15. Top 5 students by meals attended

## Optimization

The script prints `EXPLAIN QUERY PLAN` before and after these indexes:

- `meal_attendance(meal_date)`
- `subscriptions(status, student_id)`
- `payments(student_id, payment_date)`

## Run

```bash
python3 sql-with-python/10-final-mess-management/run.py
```

Schema, sample-data notes, and queries are also in `mess_management.sql`.
