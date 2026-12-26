"""Tests for Python basic assessments 01-12."""

import subprocess
import sys
from datetime import date

import pytest

from helpers import ROOT, load_module

loops = load_module("python-basic/01-loops/loops.py", "loops")
oop_advanced = load_module("python-basic/03-oop-advanced/oop_advanced.py", "oop_advanced")
oop_basics = load_module("python-basic/04-oop-basics/oop_basics.py", "oop_basics")
errors = load_module("python-basic/05-error-handling/error_handling.py", "error_handling")
files = load_module("python-basic/06-file-handling/file_handling.py", "file_handling")
functions = load_module("python-basic/07-functions/functions.py", "functions")
conditionals = load_module(
    "python-basic/08-conditional-statements/conditionals.py", "conditionals"
)
structures = load_module("python-basic/09-data-structures/data_structures.py", "data_structures")
strings = load_module("python-basic/10-string-handling/strings_and_lists.py", "strings_and_lists")
operators = load_module(
    "python-basic/11-operators-and-expressions/operators.py", "operators"
)
basics = load_module("python-basic/12-setup-and-basics/basics.py", "basics")

MODULES_DIR = ROOT / "python-basic" / "02-modules-and-libraries"
if str(MODULES_DIR) not in sys.path:
    sys.path.insert(0, str(MODULES_DIR))

import custom_math  # noqa: E402
import demo as modules_demo  # noqa: E402
import string_ops  # noqa: E402
from shapes import circle_area, rectangle_area  # noqa: E402


def run_script(relative_path, cwd=None):
    result = subprocess.run(
        [sys.executable, str(ROOT / relative_path)],
        cwd=cwd or ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_01_loops_functions():
    assert loops.multiplication_table(3, upto=3) == [
        "3 x 1 = 3",
        "3 x 2 = 6",
        "3 x 3 = 9",
    ]
    assert loops.factorial(5) == 120
    assert loops.fibonacci(6) == [0, 1, 1, 2, 3, 5]
    assert loops.is_prime(29) is True
    assert loops.is_prime(1) is False
    assert loops.reverse_number(123) == 321
    assert loops.count_digits(9081) == 4
    assert loops.sum_of_even_numbers() == 2550
    assert loops.pyramid_pattern(2) == [" *", "***"]
    assert loops.divisors(36) == [1, 2, 3, 4, 6, 9, 12, 18, 36]


def test_01_loops_script_runs():
    output = run_script("python-basic/01-loops/loops.py")
    assert "Factorial of 5: 120" in output


def test_02_modules_and_libraries():
    assert custom_math.add(8, 5) == 13
    assert custom_math.multiply(4, 6) == 24
    assert string_ops.reverse_text("abc") == "cba"
    assert string_ops.is_palindrome("Never odd or even") is True
    assert modules_demo.random_integers(seed=7) == modules_demo.random_integers(seed=7)
    assert len(modules_demo.random_integers(seed=1)) == 5
    assert modules_demo.factorial_with_math(6) == 720
    assert round(circle_area(1), 5) == round(3.141592653589793, 5)
    assert rectangle_area(4, 5) == 20
    shuffled = modules_demo.shuffle_list([1, 2, 3, 4], seed=3)
    assert sorted(shuffled) == [1, 2, 3, 4]
    assert modules_demo.date_difference(date(2026, 1, 1), date(2026, 1, 31)) == 30
    listed = modules_demo.list_files(MODULES_DIR)
    assert "demo.py" in listed
    assert "custom_math.py" in listed


def test_02_modules_script_runs():
    output = run_script(
        "python-basic/02-modules-and-libraries/demo.py",
        cwd=MODULES_DIR,
    )
    assert "custom_math.add" in output


def test_03_oop_advanced():
    assert oop_advanced.Dog("Bruno").speak() == "Bruno says woof"
    assert "silently" in oop_advanced.ElectricCar("Tesla", "Model 3", 75).start()
    assert oop_advanced.Duck().describe() == "Duck is flying and swimming"
    assert oop_advanced.print_area(oop_advanced.Square(4)) == 16
    savings = oop_advanced.SavingsAccount("Asha", 2000)
    savings.deposit(500)
    assert savings.balance == 2500
    current = oop_advanced.CurrentAccount("Ravi", 500)
    current.withdraw(800)
    assert current.balance == -300
    profile = oop_advanced.UserProfile("intern", "secret1")
    assert profile.get_username() == "intern"
    assert oop_advanced.Teacher("Meera", "Python").role() == "teacher of Python"
    assert "Spotify" in oop_advanced.Spotify().play("Night Drive")


def test_03_oop_advanced_script_runs():
    assert "Animal subclasses" in run_script("python-basic/03-oop-advanced/oop_advanced.py")


def test_04_oop_basics():
    car = oop_basics.Car("Hyundai", "i20")
    car.accelerate(40)
    car.brake(15)
    assert car.speed == 25
    account = oop_basics.BankAccount("Asha", 1000)
    account.deposit(250)
    account.withdraw(100)
    assert account.balance == 1150
    assert oop_basics.Student("Kabir", [80, 90, 70]).average() == 80
    assert oop_basics.Rectangle(5, 3).area() == 15
    assert "Meera" in oop_basics.Employee("Meera", 40000, 5000).display_salary()
    assert "Python Basics" in oop_basics.Book("Python Basics", "Skyttus", 299).display()
    assert oop_basics.Circle(7).area() == 3.14 * 49
    assert oop_basics.Laptop("Dell", 60000).discounted_price(10) == 54000
    flight = oop_basics.Flight("SK101", 2)
    flight.book_seat()
    assert flight.available_seats() == 1
    shop = oop_basics.Shop("Campus Store")
    shop.add_product("Notebook")
    assert shop.list_products() == ["Notebook"]


def test_04_oop_basics_script_runs():
    assert "Car speed" in run_script("python-basic/04-oop-basics/oop_basics.py")


def test_05_error_handling(tmp_path):
    assert errors.divide(10, 0) == "Cannot divide by zero"
    assert errors.parse_int("abc") == "Please enter a valid integer"
    assert "File not found" in errors.read_file(tmp_path / "missing.txt")
    assert errors.convert_and_divide("12", 0) == "Cannot divide by zero"
    target = tmp_path / "cleanup.txt"
    assert errors.write_with_cleanup(target, "saved") is True
    assert target.read_text(encoding="utf-8") == "saved"
    with pytest.raises(errors.InvalidAgeError):
        errors.check_adult(16)
    assert errors.get_item([1, 2, 3], 9) == "Index is out of range"
    assert "Invalid input" in str(errors.safe_two_number_operation("x", 2))
    log_path = tmp_path / "errors.log"
    errors.log_error("boom", log_path)
    assert "boom" in log_path.read_text(encoding="utf-8")
    assert errors.validate_email("asha@example.com") == "asha@example.com"
    with pytest.raises(errors.InvalidEmailError):
        errors.validate_email("not-an-email")


def test_05_error_handling_script_runs():
    output = run_script("python-basic/05-error-handling/error_handling.py")
    assert "Division by zero" in output
    log_file = ROOT / "python-basic" / "05-error-handling" / "errors.log"
    if log_file.exists():
        log_file.unlink()
    demo_file = ROOT / "python-basic" / "05-error-handling" / "cleanup_demo.txt"
    if demo_file.exists():
        demo_file.unlink()


def test_06_file_handling(tmp_path):
    notes = ROOT / "python-basic" / "06-file-handling" / "sample_data" / "notes.txt"
    more_notes = ROOT / "python-basic" / "06-file-handling" / "sample_data" / "more_notes.txt"
    csv_path = ROOT / "python-basic" / "06-file-handling" / "sample_data" / "students.csv"

    assert "Python is easy to read." in files.read_file(notes)
    assert files.count_lines(notes) == 5
    counts = files.word_count(notes)
    assert counts["python"] == 2

    sentences = tmp_path / "sentences.txt"
    files.write_sentences(sentences, ["One.", "Two.", "Three.", "Four.", "Five."])
    files.append_lines(sentences, ["Six."])
    assert files.count_lines(sentences) == 6

    matching = files.lines_containing(notes, "Python")
    assert len(matching) == 2

    replaced = tmp_path / "replaced.txt"
    files.replace_word(notes, "Python", "Coding", replaced)
    assert "Coding is easy to read." in replaced.read_text(encoding="utf-8")

    merged = tmp_path / "merged.txt"
    files.merge_files(notes, more_notes, merged)
    merged_text = merged.read_text(encoding="utf-8")
    assert "Python is easy to read." in merged_text
    assert "second sample file" in merged_text

    formatted = files.read_csv_formatted(csv_path)
    assert any("Asha" in line for line in formatted)

    backup = tmp_path / "backup.txt"
    files.backup_file(notes, backup)
    assert backup.read_text(encoding="utf-8") == notes.read_text(encoding="utf-8")


def test_06_file_handling_script_runs():
    output = run_script("python-basic/06-file-handling/file_handling.py")
    assert "Line count: 5" in output


def test_07_functions():
    assert functions.is_prime(17) is True
    assert functions.reverse_string("intern") == "nretni"
    assert functions.factorial(6) == 720
    assert functions.simple_interest(10000, 5, 2) == 1000
    assert functions.is_palindrome("level") is True
    assert functions.count_vowels("education") == 5
    assert functions.merge_lists([1, 2], [3, 4]) == [1, 2, 3, 4]
    assert functions.gcd(48, 18) == 6
    assert functions.rectangle_area(8, 5) == 40
    assert functions.is_armstrong(153) is True
    assert functions.is_armstrong(154) is False


def test_07_functions_script_runs():
    assert "Armstrong" in run_script("python-basic/07-functions/functions.py")


def test_08_conditionals():
    assert conditionals.can_vote(18) is True
    assert conditionals.grade_from_marks(86) == "B"
    assert conditionals.traffic_action("Yellow") == "Wait"
    assert "Remaining balance: 1500" in conditionals.atm_withdraw(2000, 500)
    assert conditionals.number_sign(-4) == "negative"
    assert conditionals.in_range(12, 10, 20) is True
    assert conditionals.verify_login("asha", "pass123", "asha", "pass123") == "Login successful"
    assert conditionals.electricity_bill(250) == 1700
    assert conditionals.calculate(8, 2, "/") == 4
    assert conditionals.triangle_type(5, 5, 8) == "isosceles"
    assert conditionals.triangle_type(3, 4, 5) == "scalene"
    assert conditionals.triangle_type(2, 2, 2) == "equilateral"


def test_08_conditionals_script_runs():
    assert "Grade for 86" in run_script(
        "python-basic/08-conditional-statements/conditionals.py"
    )


def test_09_data_structures():
    tuples = structures.tuple_demo()
    assert tuples["third"] == 30
    assert tuples["unpacked"] == (10, 20, 30, 40, 50)

    sets = structures.set_demo()
    assert "kiwi" in sets["fruits"]
    assert "grape" not in sets["fruits"]
    assert sets["is_subset"] is True
    assert sets["unique"] == ["apple", "banana", "mango"]

    dictionaries = structures.dictionary_demo()
    assert "Kabir" in dictionaries["marks"]
    assert "Ravi" not in dictionaries["marks"]
    assert dictionaries["has_meera"] is True
    assert dictionaries["frequency"]["python"] == 3
    assert dictionaries["top_student"] == "Meera"
    assert dictionaries["merged"]["Meera"] == 95
    assert dictionaries["from_pairs"]["name"] == "Asha"


def test_09_data_structures_script_runs():
    assert "Tuple:" in run_script("python-basic/09-data-structures/data_structures.py")


def test_10_strings_and_lists():
    demo = strings.string_demo()
    assert demo["lowercase"] == "hello skyttus intern"
    assert demo["underscored"] == "Hello_Skyttus_Intern"
    assert demo["first"] == "H"
    assert demo["last"] == "n"
    assert demo["reversed"] == "nretnI suttykS olleH"
    assert demo["has_skyttus"] is True
    assert demo["joined"] == "Hello-Skyttus-Intern"

    lists = strings.list_demo()
    assert "Inception" not in lists["movies"]
    assert lists["largest"] == 45
    assert lists["last"] == "Lagaan"
    assert lists["nested_value"] == "ECE"
    assert lists["count_45"] == 3


def test_10_strings_script_runs():
    assert "Strings:" in run_script("python-basic/10-string-handling/strings_and_lists.py")


def test_11_operators():
    assert operators.remainder(17, 5) == 2
    assert operators.is_even(8) is True
    assert operators.larger(12, 19) == 19
    assert operators.square_and_cube(4) == (16, 64)
    assert operators.are_equal(10, 10) is True
    assert operators.both_positive(3, 7) is True
    assert operators.float_to_int(9.8) == 9
    assert operators.string_number_times_ten("6") == 60
    assert operators.in_working_range(20, True) is True
    assert operators.quotient_and_remainder(17, 5) == (3, 2)


def test_11_operators_script_runs():
    assert "Remainder of 17 / 5" in run_script(
        "python-basic/11-operators-and-expressions/operators.py"
    )


def test_12_basics():
    assert basics.format_intro("Asha", 20, "Pune") == "Asha, 20, Pune"
    assert basics.add_inputs(12, 8) == 20
    assert basics.celsius_to_fahrenheit(25) == 77
    assert basics.uppercase_name("skyttus") == "SKYTTUS"
    assert basics.age_from_birth_year(2004, 2026) == 22
    assert basics.swap(3, 9) == (9, 3)
    assert basics.rectangle_area(6, 4) == 24
    assert basics.positive_or_negative(-2) == "negative"
    assert basics.average(10, 20) == 15


def test_12_basics_script_runs():
    assert "SKYTTUS" in run_script("python-basic/12-setup-and-basics/basics.py")
