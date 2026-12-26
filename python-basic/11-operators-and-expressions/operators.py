"""Operators and expressions practice."""


def remainder(a, b):
    return a % b


def is_even(number):
    return number % 2 == 0


def larger(a, b):
    return a if a >= b else b


def square_and_cube(number):
    return number ** 2, number ** 3


def are_equal(a, b):
    return a == b


def both_positive(a, b):
    return a > 0 and b > 0


def float_to_int(value):
    return int(value)


def string_number_times_ten(text):
    return int(text) * 10


def in_working_range(age, has_id):
    """Use and / or: adult with an ID, or a staff member."""
    is_adult = age >= 18
    return (is_adult and has_id) or age >= 60


def quotient_and_remainder(a, b):
    return a // b, a % b


def main():
    print("1. Remainder of 17 / 5:", remainder(17, 5))
    print("2. Is 8 even?", is_even(8))
    print("3. Larger of 12 and 19:", larger(12, 19))
    print("4. Square and cube of 4:", square_and_cube(4))
    print("5. Are 10 and 10 equal?", are_equal(10, 10))
    print("6. Are 3 and 7 both positive?", both_positive(3, 7))
    print("7. int(9.8):", float_to_int(9.8))
    print("8. '6' as int * 10:", string_number_times_ten("6"))
    print("9. Access check:", in_working_range(20, True))
    quotient, rem = quotient_and_remainder(17, 5)
    print("10. Quotient:", quotient)
    print("    Remainder:", rem)


if __name__ == "__main__":
    main()
