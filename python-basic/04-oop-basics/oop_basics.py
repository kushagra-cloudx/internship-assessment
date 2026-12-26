"""OOP basics: ten small classes with everyday methods."""


class Car:
    def __init__(self, brand, model, speed=0):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self, amount):
        if amount < 0:
            raise ValueError("Acceleration cannot be negative")
        self.speed += amount
        return self.speed

    def brake(self, amount):
        if amount < 0:
            raise ValueError("Brake amount cannot be negative")
        self.speed = max(0, self.speed - amount)
        return self.speed


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount
        return self.balance


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = list(marks)

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


class Employee:
    def __init__(self, name, salary, bonus=0):
        self.name = name
        self.salary = salary
        self.bonus = bonus

    def total_pay(self):
        return self.salary + self.bonus

    def display_salary(self):
        return (
            f"{self.name}: salary={self.salary}, "
            f"bonus={self.bonus}, total={self.total_pay()}"
        )


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        return f"{self.title} by {self.author} costs {self.price}"


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius


class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def discounted_price(self, percent):
        if percent < 0 or percent > 100:
            raise ValueError("Discount percent must be between 0 and 100")
        return self.price * (1 - percent / 100)


class Flight:
    def __init__(self, flight_no, seats):
        self.flight_no = flight_no
        self.seats = seats
        self.booked = 0

    def book_seat(self):
        if self.booked >= self.seats:
            raise ValueError("No seats left on this flight")
        self.booked += 1
        return self.seats - self.booked

    def available_seats(self):
        return self.seats - self.booked


class Shop:
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def list_products(self):
        return list(self.products)


def main():
    car = Car("Hyundai", "i20")
    car.accelerate(40)
    car.brake(15)
    print("1. Car speed:", car.speed)

    account = BankAccount("Asha", 1000)
    account.deposit(250)
    account.withdraw(100)
    print("2. Bank balance:", account.balance)

    student = Student("Kabir", [80, 90, 70])
    print("3. Student average:", student.average())

    rectangle = Rectangle(5, 3)
    print("4. Rectangle area/perimeter:", rectangle.area(), rectangle.perimeter())

    employee = Employee("Meera", 40000, 5000)
    print("5.", employee.display_salary())

    book = Book("Python Basics", "Skyttus", 299)
    print("6.", book.display())

    circle = Circle(7)
    print("7. Circle area/circumference:", circle.area(), circle.circumference())

    laptop = Laptop("Dell", 60000)
    print("8. Laptop after 10% discount:", laptop.discounted_price(10))

    flight = Flight("SK101", 2)
    flight.book_seat()
    print("9. Seats left:", flight.available_seats())

    shop = Shop("Campus Store")
    shop.add_product("Notebook")
    shop.add_product("Pen")
    print("10. Shop products:", shop.list_products())


if __name__ == "__main__":
    main()
