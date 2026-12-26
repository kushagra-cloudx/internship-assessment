"""Advanced OOP: inheritance, overriding, polymorphism, and encapsulation."""


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"


class Dog(Animal):
    def speak(self):
        return f"{self.name} says woof"


class Cat(Animal):
    def speak(self):
        return f"{self.name} says meow"


class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        return f"{self.brand} vehicle started"


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def start(self):
        return f"{self.brand} {self.model} car started"


class ElectricCar(Car):
    def __init__(self, brand, model, battery_kwh):
        super().__init__(brand, model)
        self.battery_kwh = battery_kwh

    def start(self):
        return f"{self.brand} {self.model} electric car started silently"


class Person:
    def __init__(self, name):
        self.name = name

    def role(self):
        return "person"


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def role(self):
        return f"teacher of {self.subject}"


class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def role(self):
        return f"student in grade {self.grade}"


class Flyer:
    def fly(self):
        return "flying"


class Swimmer:
    def swim(self):
        return "swimming"


class Duck(Flyer, Swimmer):
    """Multiple inheritance: a duck can fly and swim."""

    def describe(self):
        return f"Duck is {self.fly()} and {self.swim()}"


class Shape:
    def area(self):
        raise NotImplementedError("Each shape must define area()")


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


def print_area(shape):
    """Polymorphic function: works with any object that has area()."""
    return shape.area()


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


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0, interest_rate=0.04):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return self.balance

    def withdraw(self, amount):
        # Savings accounts keep a small minimum balance.
        if self.balance - amount < 500:
            raise ValueError("Savings account must keep at least 500")
        return super().withdraw(amount)


class CurrentAccount(BankAccount):
    def __init__(self, owner, balance=0, overdraft_limit=1000):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdraw amount must be positive")
        if amount > self.balance + self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self.balance -= amount
        return self.balance


class UserProfile:
    """Private attributes with getter and setter methods."""

    def __init__(self, username, password):
        self.__username = username
        self.__password = password

    def get_username(self):
        return self.__username

    def set_password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password must be at least 6 characters")
        self.__password = new_password

    def check_password(self, password):
        return self.__password == password


class MusicPlayer:
    def play(self, song):
        return f"Playing {song} on a basic music player"


class Spotify(MusicPlayer):
    def play(self, song):
        return f"Streaming {song} on Spotify"


def main():
    print("1. Animal subclasses:")
    print("  ", Dog("Bruno").speak())
    print("  ", Cat("Mimi").speak())

    print("2. Vehicle hierarchy:")
    print("  ", ElectricCar("Tesla", "Model 3", 75).start())

    print("3. Method overriding:")
    print("  ", Vehicle("Generic").start())
    print("  ", Car("Honda", "City").start())

    print("4. Multiple inheritance:", Duck().describe())

    print("5. Polymorphism:")
    print("   square area:", print_area(Square(4)))
    print("   circle area:", print_area(Circle(3)))

    print("6. Bank system:")
    savings = SavingsAccount("Asha", 2000)
    current = CurrentAccount("Ravi", 500)
    savings.deposit(500)
    current.withdraw(800)
    print("   savings balance:", savings.balance)
    print("   current balance:", current.balance)

    print("7. Private attributes:")
    profile = UserProfile("intern", "secret1")
    print("   username:", profile.get_username())
    print("   password ok:", profile.check_password("secret1"))

    print("8. Teacher and Student:")
    print("  ", Teacher("Meera", "Python").role())
    print("  ", Student("Kabir", 12).role())

    print("9. MusicPlayer override:")
    print("  ", MusicPlayer().play("Night Drive"))
    print("  ", Spotify().play("Night Drive"))

    print("10. super() in ElectricCar.start uses Car, then adds its own message.")
    print("   ", ElectricCar("Tata", "Nexon EV", 40).start())


if __name__ == "__main__":
    main()
