"""Ten reusable functions for common beginner problems."""


def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def reverse_string(text):
    return text[::-1]


def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result


def simple_interest(principal, rate, time):
    """Simple interest = (P * R * T) / 100."""
    return (principal * rate * time) / 100


def is_palindrome(text):
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(text):
    vowels = set("aeiouAEIOU")
    return sum(1 for char in text if char in vowels)


def merge_lists(first, second):
    return list(first) + list(second)


def gcd(a, b):
    """Greatest common divisor using Euclid's algorithm."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def rectangle_area(length, width):
    if length < 0 or width < 0:
        raise ValueError("Sides cannot be negative")
    return length * width


def is_armstrong(number):
    """An Armstrong number equals the sum of its digits raised to the digit count."""
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    return total == number


def main():
    print("1. Is 17 prime?", is_prime(17))
    print("2. Reverse of 'intern':", reverse_string("intern"))
    print("3. Factorial of 6:", factorial(6))
    print("4. Simple interest:", simple_interest(10000, 5, 2))
    print("5. Is 'level' a palindrome?", is_palindrome("level"))
    print("6. Vowels in 'education':", count_vowels("education"))
    print("7. Merged lists:", merge_lists([1, 2], [3, 4]))
    print("8. GCD of 48 and 18:", gcd(48, 18))
    print("9. Rectangle area:", rectangle_area(8, 5))
    print("10. Is 153 an Armstrong number?", is_armstrong(153))


if __name__ == "__main__":
    main()
