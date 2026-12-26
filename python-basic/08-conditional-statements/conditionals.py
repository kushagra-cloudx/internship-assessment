"""Conditional statement practice for everyday decisions."""


def can_vote(age):
    return age >= 18


def grade_from_marks(marks):
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    return "C"


def traffic_action(light):
    color = light.strip().lower()
    if color == "red":
        return "Stop"
    if color == "yellow":
        return "Wait"
    if color == "green":
        return "Go"
    return "Unknown signal"


def atm_withdraw(balance, amount):
    if amount <= 0:
        return "Enter a positive amount"
    if amount > balance:
        return "Insufficient balance"
    return f"Please collect cash. Remaining balance: {balance - amount}"


def number_sign(number):
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def in_range(number, start, end):
    low, high = min(start, end), max(start, end)
    return low <= number <= high


def verify_login(username, password, stored_username, stored_password):
    if username == stored_username and password == stored_password:
        return "Login successful"
    return "Invalid username or password"


def electricity_bill(units):
    """Tiered bill: first 100 units at 5, next 100 at 7, rest at 10."""
    if units < 0:
        raise ValueError("Units cannot be negative")
    if units <= 100:
        return units * 5
    if units <= 200:
        return 100 * 5 + (units - 100) * 7
    return 100 * 5 + 100 * 7 + (units - 200) * 10


def calculate(a, b, operator):
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    raise ValueError(f"Unknown operator: {operator}")


def triangle_type(a, b, c):
    sides = [a, b, c]
    if any(side <= 0 for side in sides):
        return "invalid"
    if a + b <= c or a + c <= b or b + c <= a:
        return "invalid"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isosceles"
    return "scalene"


def main():
    print("1. Can vote at 17?", can_vote(17))
    print("2. Grade for 86:", grade_from_marks(86))
    print("3. Traffic light yellow:", traffic_action("Yellow"))
    print("4. ATM:", atm_withdraw(2000, 500))
    print("5. Sign of -4:", number_sign(-4))
    print("6. 12 in range 10-20?", in_range(12, 10, 20))
    print("7. Login:", verify_login("asha", "pass123", "asha", "pass123"))
    print("8. Bill for 250 units:", electricity_bill(250))
    print("9. 8 / 2 =", calculate(8, 2, "/"))
    print("10. Triangle 5, 5, 8:", triangle_type(5, 5, 8))


if __name__ == "__main__":
    main()
