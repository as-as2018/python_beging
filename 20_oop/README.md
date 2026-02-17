# Object-Oriented Programming (OOP)

**Definition:** Object-Oriented Programming is a programming paradigm that organizes code around objects and classes. It focuses on creating reusable code through encapsulation, inheritance, and polymorphism.

---

## Table of Contents
1. [Classes and Objects](#1-classes-and-objects)
2. [The __init__ Method](#2-the-__init__-method)
3. [The self Parameter](#3-the-self-parameter)
4. [Properties (Attributes)](#4-properties-attributes)
5. [Methods](#5-methods)
6. [Inheritance](#6-inheritance)
7. [Polymorphism](#7-polymorphism)
8. [Encapsulation](#8-encapsulation)
9. [Inner (Nested) Classes](#9-inner-nested-classes)
10. [Special Methods (Magic Methods)](#10-special-methods-magic-methods)
11. [Practical Examples](#11-practical-examples)

---

## 1. Classes and Objects

### Class
**Definition:** A class is a blueprint or template for creating objects. It defines attributes (data) and methods (functions) that the objects will have.

**Syntax:**
```python
class ClassName:
    # Class body
    pass
```

### Object
**Definition:** An object is an instance of a class. It is a concrete entity created from the class blueprint.

**Example:**
```python
# Define a class
class Dog:
    """A simple Dog class"""
    pass

# Create objects (instances)
dog1 = Dog()
dog2 = Dog()

print(type(dog1))  # Output: <class '__main__.Dog'>
print(dog1)        # Output: <__main__.Dog object at 0x...>
```

---

## 2. The __init__ Method

**Definition:** The `__init__` method is a special constructor method that is automatically called when an object is created. It initializes the object's attributes.

**Syntax:**
```python
class ClassName:
    def __init__(self, parameters):
        # Initialize attributes
        self.attribute = value
```

**Example:**
```python
class Person:
    def __init__(self, name, age):
        """Initialize a Person object"""
        self.name = name
        self.age = age

# Create instances
person1 = Person("Alice", 30)
person2 = Person("Bob", 25)

print(person1.name)  # Output: Alice
print(person2.age)   # Output: 25
```

### Default Parameters in __init__
**Example:**
```python
class Car:
    def __init__(self, brand, model, year=2024):
        self.brand = brand
        self.model = model
        self.year = year

car1 = Car("Toyota", "Camry")
car2 = Car("Honda", "Civic", 2023)

print(f"{car1.brand} {car1.model} ({car1.year})")  # Output: Toyota Camry (2024)
print(f"{car2.brand} {car2.model} ({car2.year})")  # Output: Honda Civic (2023)
```

---

## 3. The self Parameter

**Definition:** `self` represents the instance of the class. It is used to access variables and methods of the class. It must be the first parameter in instance methods.

**Key Points:**
- `self` is not a keyword (you can use any name, but `self` is convention)
- It refers to the current instance of the class
- It allows access to instance attributes and methods

**Example:**
```python
class Circle:
    def __init__(self, radius):
        self.radius = radius  # self.radius is an instance attribute
    
    def area(self):
        # self is used to access instance attributes
        return 3.14159 * self.radius ** 2
    
    def circumference(self):
        # self is used to call other instance methods
        return 2 * 3.14159 * self.radius

circle = Circle(5)
print(f"Area: {circle.area():.2f}")              # Output: Area: 78.54
print(f"Circumference: {circle.circumference():.2f}")  # Output: Circumference: 31.42
```

### Why self is needed
**Example:**
```python
class Counter:
    def __init__(self):
        self.count = 0  # Each instance has its own count
    
    def increment(self):
        self.count += 1
    
    def get_count(self):
        return self.count

# Two separate instances with separate counts
counter1 = Counter()
counter2 = Counter()

counter1.increment()
counter1.increment()
counter2.increment()

print(counter1.get_count())  # Output: 2
print(counter2.get_count())  # Output: 1
```

---

## 4. Properties (Attributes)

**Definition:** Properties (or attributes) are variables that belong to a class or instance. They store data associated with objects.

### Instance Attributes
**Definition:** Variables that belong to a specific instance of a class.

**Example:**
```python
class Student:
    def __init__(self, name, grade):
        self.name = name    # Instance attribute
        self.grade = grade  # Instance attribute

student1 = Student("Alice", "A")
student2 = Student("Bob", "B")

print(student1.name)   # Output: Alice
print(student2.name)   # Output: Bob
```

### Class Attributes
**Definition:** Variables shared by all instances of a class.

**Example:**
```python
class Dog:
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    def __init__(self, name, breed):
        # Instance attributes (unique to each instance)
        self.name = name
        self.breed = breed

dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Bulldog")

# All instances share the same species
print(dog1.species)  # Output: Canis familiaris
print(dog2.species)  # Output: Canis familiaris

# But have different instance attributes
print(dog1.name)     # Output: Buddy
print(dog2.name)     # Output: Max
```

### Property Decorator (@property)
**Definition:** Allows you to define methods that can be accessed like attributes.

**Example:**
```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Get temperature in Celsius"""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit"""
        return self._celsius * 9/5 + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature using Fahrenheit"""
        self._celsius = (value - 32) * 5/9

temp = Temperature(25)
print(f"{temp.celsius}°C")     # Output: 25°C
print(f"{temp.fahrenheit}°F")  # Output: 77.0°F

temp.fahrenheit = 86
print(f"{temp.celsius}°C")     # Output: 30.0°C
```

---

## 5. Methods

**Definition:** Methods are functions defined inside a class that describe the behaviors of objects.

### Instance Methods
**Definition:** Methods that operate on instance data and can access instance attributes using `self`.

**Example:**
```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        """Calculate area"""
        return self.width * self.height
    
    def perimeter(self):
        """Calculate perimeter"""
        return 2 * (self.width + self.height)
    
    def is_square(self):
        """Check if rectangle is a square"""
        return self.width == self.height

rect = Rectangle(5, 10)
print(f"Area: {rect.area()}")           # Output: Area: 50
print(f"Perimeter: {rect.perimeter()}")  # Output: Perimeter: 30
print(f"Is square: {rect.is_square()}")  # Output: Is square: False
```

### Class Methods
**Definition:** Methods that work with class attributes and are bound to the class, not instances. Decorated with `@classmethod`.

**Example:**
```python
class Employee:
    # Class attribute
    raise_amount = 1.04
    num_employees = 0
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.num_employees += 1
    
    @classmethod
    def set_raise_amount(cls, amount):
        """Set the raise amount for all employees"""
        cls.raise_amount = amount
    
    @classmethod
    def from_string(cls, emp_str):
        """Create employee from string (alternative constructor)"""
        name, salary = emp_str.split('-')
        return cls(name, int(salary))
    
    def apply_raise(self):
        self.salary = int(self.salary * self.raise_amount)

# Using class method
Employee.set_raise_amount(1.05)

# Using alternative constructor
emp1 = Employee.from_string("John-50000")
print(f"{emp1.name}: ${emp1.salary}")  # Output: John: $50000
```

### Static Methods
**Definition:** Methods that don't access instance or class data. They are like regular functions but belong to the class namespace. Decorated with `@staticmethod`.

**Example:**
```python
class Math:
    @staticmethod
    def add(x, y):
        """Add two numbers"""
        return x + y
    
    @staticmethod
    def is_even(num):
        """Check if number is even"""
        return num % 2 == 0
    
    @staticmethod
    def factorial(n):
        """Calculate factorial"""
        if n <= 1:
            return 1
        return n * Math.factorial(n - 1)

# Call static methods without creating instance
print(Math.add(5, 3))        # Output: 8
print(Math.is_even(10))      # Output: True
print(Math.factorial(5))     # Output: 120
```

---

## 6. Inheritance

**Definition:** Inheritance allows a class (child/derived class) to inherit attributes and methods from another class (parent/base class). It promotes code reusability.

**Syntax:**
```python
class ParentClass:
    # Parent class code
    pass

class ChildClass(ParentClass):
    # Child class code
    pass
```

### Basic Inheritance
**Example:**
```python
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        return f"{self.name} makes a sound"
    
    def info(self):
        return f"{self.name} is a {self.species}"

class Dog(Animal):
    def __init__(self, name, breed):
        # Call parent constructor
        super().__init__(name, "Dog")
        self.breed = breed
    
    def make_sound(self):
        # Override parent method
        return f"{self.name} barks"
    
    def fetch(self):
        # New method specific to Dog
        return f"{self.name} is fetching the ball"

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Cat")
    
    def make_sound(self):
        return f"{self.name} meows"

# Create instances
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers")

print(dog.info())         # Output: Buddy is a Dog (inherited)
print(dog.make_sound())   # Output: Buddy barks (overridden)
print(dog.fetch())        # Output: Buddy is fetching the ball (new method)

print(cat.make_sound())   # Output: Whiskers meows
```

### Multiple Inheritance
**Definition:** A class can inherit from multiple parent classes.

**Example:**
```python
class Flyer:
    def fly(self):
        return "Flying in the sky"

class Swimmer:
    def swim(self):
        return "Swimming in water"

class Duck(Flyer, Swimmer):
    def __init__(self, name):
        self.name = name
    
    def quack(self):
        return f"{self.name} says quack!"

duck = Duck("Donald")
print(duck.fly())     # Output: Flying in the sky (from Flyer)
print(duck.swim())    # Output: Swimming in water (from Swimmer)
print(duck.quack())   # Output: Donald says quack!
```

### Method Resolution Order (MRO)
**Example:**
```python
class A:
    def method(self):
        return "A"

class B(A):
    def method(self):
        return "B"

class C(A):
    def method(self):
        return "C"

class D(B, C):
    pass

d = D()
print(d.method())  # Output: B (follows MRO: D -> B -> C -> A)
print(D.mro())     # Show method resolution order
```

---

## 7. Polymorphism

**Definition:** Polymorphism means "many forms." It allows objects of different classes to be treated as objects of a common parent class. The same method name can behave differently based on the object.

### Method Overriding
**Example:**
```python
class Shape:
    def area(self):
        pass
    
    def describe(self):
        return "This is a shape"

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        return 0.5 * self.base * self.height

# Polymorphism in action
shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 8)
]

for shape in shapes:
    print(f"{shape.__class__.__name__} area: {shape.area():.2f}")
# Output:
# Circle area: 78.54
# Rectangle area: 24.00
# Triangle area: 12.00
```

### Duck Typing
**Definition:** "If it walks like a duck and quacks like a duck, it's a duck." Python doesn't require strict type checking.

**Example:**
```python
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Duck:
    def speak(self):
        return "Quack!"

class Person:
    def speak(self):
        return "Hello!"

def make_it_speak(entity):
    """Works with any object that has a speak method"""
    print(entity.speak())

# All different types, but all have speak()
animals = [Dog(), Cat(), Duck(), Person()]

for animal in animals:
    make_it_speak(animal)
# Output:
# Woof!
# Meow!
# Quack!
# Hello!
```

### Operator Overloading
**Example:**
```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        """Override + operator"""
        return Vector(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        """Override string representation"""
        return f"Vector({self.x}, {self.y})"
    
    def __eq__(self, other):
        """Override == operator"""
        return self.x == other.x and self.y == other.y

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2  # Uses __add__

print(v3)  # Output: Vector(6, 8) (Uses __str__)
print(v1 == Vector(2, 3))  # Output: True (Uses __eq__)
```

---

## 8. Encapsulation

**Definition:** Encapsulation is the bundling of data (attributes) and methods that operate on that data within a single unit (class). It also involves restricting direct access to some components.

### Access Modifiers
- **Public:** Accessible from anywhere (no underscore)
- **Protected:** Intended for internal use (single underscore `_`)
- **Private:** Name mangled to prevent access (double underscore `__`)

**Example:**
```python
class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number  # Public
        self._balance = balance               # Protected (convention)
        self.__pin = "1234"                   # Private (name mangled)
    
    def deposit(self, amount):
        """Public method"""
        if amount > 0:
            self._balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        """Public method"""
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        return False
    
    def get_balance(self):
        """Public method to access protected attribute"""
        return self._balance
    
    def __validate_pin(self, pin):
        """Private method"""
        return pin == self.__pin
    
    def verify_pin(self, pin):
        """Public method to access private method"""
        return self.__validate_pin(pin)

account = BankAccount("123456", 1000)

# Public access
print(account.account_number)  # Output: 123456

# Protected (accessible but not recommended)
print(account._balance)  # Output: 1000

# Private (name mangled - not easily accessible)
# print(account.__pin)  # AttributeError
# But can still be accessed with name mangling:
print(account._BankAccount__pin)  # Output: 1234 (not recommended!)

# Use public methods
account.deposit(500)
print(account.get_balance())  # Output: 1500
print(account.verify_pin("1234"))  # Output: True
```

### Getters and Setters
**Example:**
```python
class Product:
    def __init__(self, name, price):
        self._name = name
        self._price = price
    
    # Getter for price
    @property
    def price(self):
        return self._price
    
    # Setter for price with validation
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value
    
    # Getter for name
    @property
    def name(self):
        return self._name
    
    # Read-only property (no setter)
    @property
    def display_price(self):
        return f"${self._price:.2f}"

product = Product("Laptop", 999.99)
print(product.price)          # Output: 999.99 (uses getter)
print(product.display_price)  # Output: $999.99

product.price = 899.99        # Uses setter
print(product.price)          # Output: 899.99

# product.price = -100       # Raises ValueError
```

---

## 9. Inner (Nested) Classes

**Definition:** A class defined inside another class. Inner classes are used to logically group classes that are only used in one place.

**Example:**
```python
class University:
    def __init__(self, name):
        self.name = name
        self.departments = []
    
    class Department:
        """Inner class"""
        def __init__(self, dept_name):
            self.dept_name = dept_name
            self.courses = []
        
        def add_course(self, course):
            self.courses.append(course)
        
        def list_courses(self):
            return self.courses
    
    def add_department(self, dept_name):
        dept = self.Department(dept_name)
        self.departments.append(dept)
        return dept

# Create university
uni = University("MIT")

# Create departments using inner class
cs_dept = uni.add_department("Computer Science")
math_dept = uni.add_department("Mathematics")

# Add courses
cs_dept.add_course("Data Structures")
cs_dept.add_course("Algorithms")
math_dept.add_course("Calculus")

print(f"{uni.name} Departments:")
for dept in uni.departments:
    print(f"  {dept.dept_name}: {dept.list_courses()}")
# Output:
# MIT Departments:
#   Computer Science: ['Data Structures', 'Algorithms']
#   Mathematics: ['Calculus']
```

### Creating Inner Class Instances
**Example:**
```python
class Outer:
    def __init__(self):
        self.value = "Outer"
    
    class Inner:
        def __init__(self):
            self.value = "Inner"
        
        def display(self):
            return f"I am from {self.value} class"
    
    def create_inner(self):
        return self.Inner()

# Method 1: Create through outer class
outer = Outer()
inner1 = outer.create_inner()
print(inner1.display())  # Output: I am from Inner class

# Method 2: Direct access to inner class
inner2 = Outer.Inner()
print(inner2.display())  # Output: I am from Inner class
```

---

## 10. Special Methods (Magic Methods)

**Definition:** Special methods (also called magic methods or dunder methods) are predefined methods with double underscores. They enable operator overloading and customization.

**Common Magic Methods:**

**Example:**
```python
class Book:
    def __init__(self, title, author, pages):
        """Constructor"""
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        """String representation for users"""
        return f"{self.title} by {self.author}"
    
    def __repr__(self):
        """String representation for developers"""
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    def __len__(self):
        """Length of the book (pages)"""
        return self.pages
    
    def __eq__(self, other):
        """Equality comparison"""
        return self.title == other.title and self.author == other.author
    
    def __lt__(self, other):
        """Less than comparison (by pages)"""
        return self.pages < other.pages
    
    def __add__(self, other):
        """Add pages of two books"""
        return self.pages + other.pages

book1 = Book("1984", "George Orwell", 328)
book2 = Book("Animal Farm", "George Orwell", 112)

print(str(book1))       # Output: 1984 by George Orwell (__str__)
print(repr(book1))      # Output: Book('1984', 'George Orwell', 328) (__repr__)
print(len(book1))       # Output: 328 (__len__)
print(book1 == book2)   # Output: False (__eq__)
print(book2 < book1)    # Output: True (__lt__)
print(book1 + book2)    # Output: 440 (__add__)
```

### Context Manager
**Example:**
```python
class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """Called when entering 'with' block"""
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Called when exiting 'with' block"""
        if self.file:
            self.file.close()

# Usage with 'with' statement
with FileManager('test.txt', 'w') as f:
    f.write('Hello, World!')
# File is automatically closed after the block
```

---

## 11. Practical Examples

### Example 1: Complete Banking System
```python
class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = {}
    
    class Account:
        def __init__(self, account_id, holder_name, initial_balance=0):
            self.account_id = account_id
            self.holder_name = holder_name
            self.__balance = initial_balance
            self.transactions = []
        
        def deposit(self, amount):
            if amount > 0:
                self.__balance += amount
                self.transactions.append(f"Deposit: +${amount}")
                return True
            return False
        
        def withdraw(self, amount):
            if 0 < amount <= self.__balance:
                self.__balance -= amount
                self.transactions.append(f"Withdrawal: -${amount}")
                return True
            return False
        
        def get_balance(self):
            return self.__balance
        
        def statement(self):
            return f"Account {self.account_id} - Balance: ${self.__balance}"
    
    def create_account(self, account_id, holder_name, initial_balance=0):
        account = self.Account(account_id, holder_name, initial_balance)
        self.accounts[account_id] = account
        return account
    
    def get_account(self, account_id):
        return self.accounts.get(account_id)

# Usage
bank = Bank("My Bank")
acc1 = bank.create_account("001", "Alice", 1000)
acc2 = bank.create_account("002", "Bob", 500)

acc1.deposit(500)
acc1.withdraw(200)
print(acc1.statement())  # Output: Account 001 - Balance: $1300
```

### Example 2: Employee Management System
```python
class Employee:
    raise_amount = 1.04
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    def apply_raise(self):
        self.salary = int(self.salary * self.raise_amount)
    
    def __str__(self):
        return f"{self.name} - ${self.salary}"

class Developer(Employee):
    raise_amount = 1.10
    
    def __init__(self, name, salary, prog_lang):
        super().__init__(name, salary)
        self.prog_lang = prog_lang
    
    def __str__(self):
        return f"{self.name} - ${self.salary} ({self.prog_lang} Developer)"

class Manager(Employee):
    def __init__(self, name, salary, employees=None):
        super().__init__(name, salary)
        self.employees = employees if employees else []
    
    def add_employee(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)
    
    def remove_employee(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)
    
    def print_employees(self):
        for emp in self.employees:
            print(f"  -> {emp}")

# Create employees
dev1 = Developer("Alice", 80000, "Python")
dev2 = Developer("Bob", 75000, "JavaScript")
mgr = Manager("Charlie", 90000)

# Manager manages developers
mgr.add_employee(dev1)
mgr.add_employee(dev2)

print(f"Manager: {mgr}")
print("Manages:")
mgr.print_employees()
# Output:
# Manager: Charlie - $90000
# Manages:
#   -> Alice - $80000 (Python Developer)
#   -> Bob - $75000 (JavaScript Developer)
```

### Example 3: Library Management System
```python
from datetime import datetime, timedelta

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []
    
    class Book:
        def __init__(self, isbn, title, author):
            self.isbn = isbn
            self.title = title
            self.author = author
            self.is_available = True
            self.borrowed_by = None
            self.due_date = None
        
        def __str__(self):
            status = "Available" if self.is_available else f"Borrowed (Due: {self.due_date})"
            return f"{self.title} by {self.author} - {status}"
    
    class Member:
        def __init__(self, member_id, name):
            self.member_id = member_id
            self.name = name
            self.borrowed_books = []
        
        def can_borrow(self):
            return len(self.borrowed_books) < 3
        
        def __str__(self):
            return f"Member {self.member_id}: {self.name} ({len(self.borrowed_books)} books borrowed)"
    
    def add_book(self, isbn, title, author):
        book = self.Book(isbn, title, author)
        self.books.append(book)
        return book
    
    def add_member(self, member_id, name):
        member = self.Member(member_id, name)
        self.members.append(member)
        return member
    
    def borrow_book(self, member, book):
        if book.is_available and member.can_borrow():
            book.is_available = False
            book.borrowed_by = member
            book.due_date = datetime.now() + timedelta(days=14)
            member.borrowed_books.append(book)
            return True
        return False
    
    def return_book(self, member, book):
        if book in member.borrowed_books:
            book.is_available = True
            book.borrowed_by = None
            book.due_date = None
            member.borrowed_books.remove(book)
            return True
        return False

# Usage
library = Library("City Library")

# Add books
book1 = library.add_book("001", "Python Crash Course", "Eric Matthes")
book2 = library.add_book("002", "Clean Code", "Robert Martin")

# Add member
member = library.add_member("M001", "Alice")

# Borrow book
library.borrow_book(member, book1)

print(member)  # Output: Member M001: Alice (1 books borrowed)
print(book1)   # Output: Python Crash Course by Eric Matthes - Borrowed (Due: ...)
```

---

## Summary

| Concept | Description | Example |
|---------|-------------|---------|
| **Class** | Blueprint for objects | `class Dog:` |
| **Object** | Instance of a class | `dog = Dog()` |
| **__init__** | Constructor method | `def __init__(self, name):` |
| **self** | Reference to current instance | `self.name = name` |
| **Properties** | Object attributes | `self.age = 25` |
| **Methods** | Object functions | `def bark(self):` |
| **Inheritance** | Deriving from parent class | `class Puppy(Dog):` |
| **Polymorphism** | Same method, different behavior | Method overriding |
| **Encapsulation** | Data hiding | `self.__private` |
| **Inner Classes** | Class within a class | `class Inner:` inside class |

---

## Key Principles of OOP

1. **Encapsulation:** Bundle data and methods, hide internal details
2. **Inheritance:** Reuse code from parent classes
3. **Polymorphism:** Different objects respond to same method differently
4. **Abstraction:** Hide complex implementation, show only necessary features
