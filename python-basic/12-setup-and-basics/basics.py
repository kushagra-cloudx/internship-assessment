"""Python setup and basics: nine starter tasks.

The demo uses sample values so the script can run without typing.
Each function still accepts the values you would normally enter.
"""


def format_intro(name, age, city):
    return f"{name}, {age}, {city}"


def add_inputs(first, second):
    return float(first) + float(second)


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def uppercase_name(name):
    return name.upper()


def age_from_birth_year(birth_year, current_year=2026):
    return current_year - birth_year


def swap(a, b):
    a, b = b, a
    return a, b


def rectangle_area(length, width):
    return length * width


def positive_or_negative(number):
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"


def average(a, b):
    return (a + b) / 2


def main():
    print("1.", format_intro("Asha", 20, "Pune"))
    print("2. Sum:", add_inputs(12, 8))
    print("3. 25 C in F:", celsius_to_fahrenheit(25))
    print("4. Uppercase:", uppercase_name("skyttus"))
    print("5. Age from 2004:", age_from_birth_year(2004))
    print("6. Swap 3 and 9:", swap(3, 9))
    print("7. Rectangle area:", rectangle_area(6, 4))
    print("8. -2 is", positive_or_negative(-2))
    print("9. Average of 10 and 20:", average(10, 20))


if __name__ == "__main__":
    main()
