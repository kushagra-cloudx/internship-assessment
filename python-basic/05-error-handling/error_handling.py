"""Error handling practice: try/except, finally, custom errors, and logging."""

import logging
import os
import re


class InvalidAgeError(Exception):
    """Raised when age is below 18."""


class InvalidEmailError(Exception):
    """Raised when an email address does not look valid."""


def divide(a, b):
    """Divide two numbers and handle division by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"


def parse_int(value):
    """Convert a value to int and handle invalid input."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return "Please enter a valid integer"


def read_file(path):
    """Read a file and handle a missing path."""
    try:
        with open(path, encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return f"File not found: {path}"


def convert_and_divide(text, divisor):
    """Show multiple exception blocks for conversion and division."""
    try:
        number = int(text)
        return number / divisor
    except ValueError:
        return "Value is not an integer"
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Unsupported type"


def write_with_cleanup(path, text):
    """Write to a file and always close it in finally."""
    file = None
    try:
        file = open(path, "w", encoding="utf-8")
        file.write(text)
        return True
    except OSError as error:
        return f"Could not write file: {error}"
    finally:
        if file is not None:
            file.close()


def check_adult(age):
    """Raise a custom exception when age is below 18."""
    if age < 18:
        raise InvalidAgeError("Age must be 18 or older")
    return "Access granted"


def get_item(items, index):
    """Return a list item and handle IndexError."""
    try:
        return items[index]
    except IndexError:
        return "Index is out of range"


def safe_two_number_operation(first, second, operator="/"):
    """Take two values and handle conversion, operator, and math errors."""
    try:
        a = float(first)
        b = float(second)
        if operator == "+":
            return a + b
        if operator == "-":
            return a - b
        if operator == "*":
            return a * b
        if operator == "/":
            return a / b
        raise ValueError(f"Unknown operator: {operator}")
    except ValueError as error:
        return f"Invalid input: {error}"
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Both values must be numbers"


def log_error(message, log_path):
    """Write an error message to a log file instead of printing it."""
    logger = logging.getLogger("assessment_errors")
    logger.setLevel(logging.ERROR)
    logger.handlers.clear()
    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
    logger.addHandler(handler)
    logger.error(message)
    handler.close()
    logger.handlers.clear()
    return log_path


def validate_email(email):
    """Raise InvalidEmailError when the email format is wrong."""
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if not isinstance(email, str) or not re.match(pattern, email):
        raise InvalidEmailError(f"Invalid email: {email}")
    return email


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(here, "errors.log")
    temp_path = os.path.join(here, "cleanup_demo.txt")

    print("1. Division by zero:", divide(10, 0))
    print("2. Invalid integer:", parse_int("abc"))
    print("3. Missing file:", read_file("missing.txt"))
    print("4. Multiple except blocks:", convert_and_divide("12", 0))
    print("5. finally cleanup:", write_with_cleanup(temp_path, "saved"))
    try:
        check_adult(16)
    except InvalidAgeError as error:
        print("6. Custom age error:", error)
    print("7. IndexError:", get_item([1, 2, 3], 9))
    print("8. Two-number errors:", safe_two_number_operation("x", 2))
    log_error("Sample error for the assessment", log_path)
    print("9. Logged error to", log_path)
    try:
        validate_email("not-an-email")
    except InvalidEmailError as error:
        print("10. Email error:", error)

    if os.path.exists(temp_path):
        os.remove(temp_path)


if __name__ == "__main__":
    main()
