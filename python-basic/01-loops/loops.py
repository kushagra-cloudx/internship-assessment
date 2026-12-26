"""Python loops: ten small practice tasks."""


def print_one_to_ten():
    """Print numbers from 1 to 10."""
    for number in range(1, 11):
        print(number)


def multiplication_table(number, upto=10):
    """Return the multiplication table for a number as a list of lines."""
    lines = []
    for i in range(1, upto + 1):
        lines.append(f"{number} x {i} = {number * i}")
    return lines


def factorial(number):
    """Find the factorial of a non-negative integer using a loop."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result


def fibonacci(n):
    """Generate the first n Fibonacci numbers, starting from 0, 1."""
    if n <= 0:
        return []
    sequence = [0]
    if n == 1:
        return sequence
    sequence.append(1)
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def is_prime(number):
    """Return True if number is a prime number."""
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def reverse_number(number):
    """Reverse the digits of a number. Example: 123 -> 321."""
    sign = -1 if number < 0 else 1
    remaining = abs(number)
    reversed_value = 0
    while remaining > 0:
        reversed_value = reversed_value * 10 + remaining % 10
        remaining //= 10
    return sign * reversed_value


def count_digits(number):
    """Count how many digits are in a number."""
    remaining = abs(number)
    if remaining == 0:
        return 1
    count = 0
    while remaining > 0:
        count += 1
        remaining //= 10
    return count


def sum_of_even_numbers(start=1, end=100):
    """Find the sum of even numbers between start and end, inclusive."""
    total = 0
    for number in range(start, end + 1):
        if number % 2 == 0:
            total += number
    return total


def pyramid_pattern(rows):
    """Return a star pyramid with the given number of rows."""
    lines = []
    for row in range(1, rows + 1):
        spaces = " " * (rows - row)
        stars = "*" * (2 * row - 1)
        lines.append(spaces + stars)
    return lines


def divisors(number):
    """Find all positive divisors of a number."""
    if number == 0:
        raise ValueError("Zero has infinitely many divisors")
    number = abs(number)
    found = []
    for i in range(1, number + 1):
        if number % i == 0:
            found.append(i)
    return found


def main():
    print("1. Numbers from 1 to 10:")
    print_one_to_ten()

    print("\n2. Multiplication table for 7:")
    for line in multiplication_table(7):
        print(line)

    print("\n3. Factorial of 5:", factorial(5))
    print("4. First 8 Fibonacci numbers:", fibonacci(8))
    print("5. Is 29 prime?", is_prime(29))
    print("6. Reverse of 12345:", reverse_number(12345))
    print("7. Digits in 9081:", count_digits(9081))
    print("8. Sum of even numbers from 1 to 100:", sum_of_even_numbers())

    print("\n9. Pyramid with 5 rows:")
    for line in pyramid_pattern(5):
        print(line)

    print("\n10. Divisors of 36:", divisors(36))


if __name__ == "__main__":
    main()
