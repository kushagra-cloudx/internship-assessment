"""Demo that uses custom modules, a package, and the standard library."""

import math
import os
import random
from datetime import datetime, date

import custom_math
from string_ops import count_vowels, is_palindrome, reverse_text, shout
from shapes import circle_area, rectangle_area


def random_integers(count=5, low=1, high=100, seed=None):
    """Generate `count` random integers. Pass seed for repeatable results."""
    rng = random.Random(seed)
    numbers = []
    for _ in range(count):
        numbers.append(rng.randint(low, high))
    return numbers


def current_datetime():
    """Return the current date and time as a readable string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def factorial_with_math(number):
    """Find factorial using the math module."""
    return math.factorial(number)


def shuffle_list(items, seed=None):
    """Return a shuffled copy of a list."""
    rng = random.Random(seed)
    copied = list(items)
    rng.shuffle(copied)
    return copied


def date_difference(start, end):
    """Return the number of days between two date objects or YYYY-MM-DD strings."""
    if isinstance(start, str):
        start = date.fromisoformat(start)
    if isinstance(end, str):
        end = date.fromisoformat(end)
    return abs((end - start).days)


def list_files(directory):
    """List files (not folders) in a directory using the os module."""
    names = []
    for entry in os.listdir(directory):
        full_path = os.path.join(directory, entry)
        if os.path.isfile(full_path):
            names.append(entry)
    return sorted(names)


def main():
    here = os.path.dirname(os.path.abspath(__file__))

    print("1. custom_math.add(8, 5) =", custom_math.add(8, 5))
    print("2. reverse_text('skyttus') =", reverse_text("skyttus"))
    print("3. Five random integers:", random_integers(seed=7))
    print("4. Current date and time:", current_datetime())
    print("5. math.factorial(6) =", factorial_with_math(6))
    print("6. Circle area (r=3):", round(circle_area(3), 2))
    print("   Rectangle area (4 x 5):", rectangle_area(4, 5))
    print("7. Imported string helpers:")
    print("   vowels in 'assessment':", count_vowels("assessment"))
    print("   is 'Never odd or even' a palindrome?", is_palindrome("Never odd or even"))
    print("   shout('hello'):", shout("hello"))
    print("8. Shuffled list:", shuffle_list(["a", "b", "c", "d"], seed=3))
    print("9. Days between 2026-01-01 and 2026-01-31:", date_difference("2026-01-01", "2026-01-31"))
    print("10. Files in this folder:", list_files(here))


if __name__ == "__main__":
    main()
