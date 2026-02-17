# Functions

**Definition:** A function is a reusable block of code that performs a specific task. Functions help organize code, avoid repetition, and make programs more modular and maintainable.

---

## Table of Contents
1. [Basic Function Definition](#1-basic-function-definition)
2. [Function Arguments and Parameters](#2-function-arguments-and-parameters)
3. [Return Values](#3-return-values)
4. [*args and **kwargs](#4-args-and-kwargs)
5. [Variable Scope](#5-variable-scope)
6. [Lambda Functions](#6-lambda-functions)
7. [Recursion](#7-recursion)
8. [Generators](#8-generators)
9. [Decorators](#9-decorators)
10. [Best Practices](#10-best-practices)

---

## 1. Basic Function Definition

**Definition:** Functions are defined using the `def` keyword, followed by the function name, parameters in parentheses, and a colon. The function body is indented.

**Syntax:**
```python
def function_name(parameters):
    """Docstring (optional but recommended)"""
    # Function body
    return value  # Optional
```

**Example:**
```python
# Simple function without parameters
def greet():
    """Prints a greeting message"""
    print("Hello, World!")

greet()  # Output: Hello, World!

# Function with parameters
def greet_person(name):
    """Greets a person by name"""
    print(f"Hello, {name}!")

greet_person("Alice")  # Output: Hello, Alice!

# Function with docstring
def add(a, b):
    """
    Adds two numbers and returns the result.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Sum of a and b
    """
    return a + b

print(add(5, 3))  # Output: 8
```

---

## 2. Function Arguments and Parameters

### Positional Arguments
**Definition:** Arguments passed to a function in the order they are defined.

**Example:**
```python
def introduce(name, age, city):
    print(f"My name is {name}, I'm {age} years old, and I live in {city}")

introduce("Bob", 25, "New York")
# Output: My name is Bob, I'm 25 years old, and I live in New York
```

### Default Arguments
**Definition:** Parameters with default values that are used when no argument is provided.

**Example:**
```python
def greet(name, greeting="Hello"):
    """Greet someone with a customizable greeting"""
    print(f"{greeting}, {name}!")

greet("Alice")              # Output: Hello, Alice!
greet("Bob", "Hi")          # Output: Hi, Bob!
greet("Charlie", "Hey")     # Output: Hey, Charlie!

# Default values can be any expression
def create_list(value, size=5):
    return [value] * size

print(create_list(0))       # Output: [0, 0, 0, 0, 0]
print(create_list('x', 3))  # Output: ['x', 'x', 'x']
```

### Keyword Arguments
**Definition:** Arguments passed by explicitly naming the parameter.

**Example:**
```python
def book_ticket(passenger, destination, seat_class="Economy", meal="Vegetarian"):
    print(f"Passenger: {passenger}")
    print(f"Destination: {destination}")
    print(f"Class: {seat_class}")
    print(f"Meal: {meal}")

# Using keyword arguments (order doesn't matter)
book_ticket(destination="London", passenger="John", meal="Non-Veg")
# Output:
# Passenger: John
# Destination: London
# Class: Economy
# Meal: Non-Veg

# Mix positional and keyword arguments
book_ticket("Jane", "Paris", meal="Vegan")
# Output:
# Passenger: Jane
# Destination: Paris
# Class: Economy
# Meal: Vegan
```

### Positional-Only and Keyword-Only Parameters
**Definition:** Parameters that can only be passed in specific ways (Python 3.8+).

**Example:**
```python
# Positional-only parameters (before /)
def positional_only(a, b, /, c):
    return a + b + c

print(positional_only(1, 2, 3))      # ✓ Valid
print(positional_only(1, 2, c=3))    # ✓ Valid
# print(positional_only(a=1, b=2, c=3))  # ✗ Error!

# Keyword-only parameters (after *)
def keyword_only(a, *, b, c):
    return a + b + c

print(keyword_only(1, b=2, c=3))     # ✓ Valid
# print(keyword_only(1, 2, 3))       # ✗ Error!

# Combining both
def combined(a, /, b, *, c):
    return a + b + c

print(combined(1, 2, c=3))           # ✓ Valid
print(combined(1, b=2, c=3))         # ✓ Valid
```

---

## 3. Return Values

**Definition:** Functions can return values using the `return` statement. If no return is specified, the function returns `None`.

**Example:**
```python
# Single return value
def square(n):
    return n * n

result = square(5)
print(result)  # Output: 25

# Multiple return values (returns a tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)

minimum, maximum = get_min_max([1, 5, 3, 9, 2])
print(f"Min: {minimum}, Max: {maximum}")  # Output: Min: 1, Max: 9

# Early return
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

print(divide(10, 2))  # Output: 5.0
print(divide(10, 0))  # Output: Cannot divide by zero

# No return (returns None)
def print_message(msg):
    print(msg)
    # No return statement

result = print_message("Hello")
print(result)  # Output: None
```

---

## 4. *args and **kwargs

### *args (Variable Positional Arguments)
**Definition:** Allows a function to accept any number of positional arguments. They are collected into a tuple.

**Example:**
```python
def sum_all(*args):
    """Sum any number of arguments"""
    total = 0
    for num in args:
        total += num
    return total

print(sum_all(1, 2, 3))           # Output: 6
print(sum_all(10, 20, 30, 40))    # Output: 100
print(sum_all(5))                 # Output: 5

# Combining regular parameters with *args
def greet_all(greeting, *names):
    for name in names:
        print(f"{greeting}, {name}!")

greet_all("Hello", "Alice", "Bob", "Charlie")
# Output:
# Hello, Alice!
# Hello, Bob!
# Hello, Charlie!

# *args is a tuple
def show_args(*args):
    print(f"Type: {type(args)}")
    print(f"Args: {args}")

show_args(1, 2, 3, 4)
# Output:
# Type: <class 'tuple'>
# Args: (1, 2, 3, 4)
```

### **kwargs (Variable Keyword Arguments)
**Definition:** Allows a function to accept any number of keyword arguments. They are collected into a dictionary.

**Example:**
```python
def print_info(**kwargs):
    """Print all keyword arguments"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="Boston")
# Output:
# name: Alice
# age: 30
# city: Boston

# Combining parameters, *args, and **kwargs
def complex_function(required, *args, optional="default", **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Optional: {optional}")
    print(f"Kwargs: {kwargs}")

complex_function(1, 2, 3, optional="custom", x=10, y=20)
# Output:
# Required: 1
# Args: (2, 3)
# Optional: custom
# Kwargs: {'x': 10, 'y': 20}

# **kwargs is a dictionary
def show_kwargs(**kwargs):
    print(f"Type: {type(kwargs)}")
    print(f"Kwargs: {kwargs}")

show_kwargs(a=1, b=2, c=3)
# Output:
# Type: <class 'dict'>
# Kwargs: {'a': 1, 'b': 2, 'c': 3}
```

### Unpacking Arguments
**Example:**
```python
# Unpacking lists/tuples with *
def add_three(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
print(add_three(*numbers))  # Output: 6

# Unpacking dictionaries with **
def create_profile(name, age, city):
    return f"{name}, {age} years old, from {city}"

data = {'name': 'John', 'age': 28, 'city': 'NYC'}
print(create_profile(**data))  # Output: John, 28 years old, from NYC
```

---

## 5. Variable Scope

**Definition:** Scope determines where a variable can be accessed. Python has four scopes: Local, Enclosing, Global, and Built-in (LEGB rule).

### Local Scope
**Example:**
```python
def my_function():
    x = 10  # Local variable
    print(f"Inside function: {x}")

my_function()  # Output: Inside function: 10
# print(x)  # Error! x is not accessible outside the function
```

### Global Scope
**Example:**
```python
x = 20  # Global variable

def show_global():
    print(f"Global x: {x}")

show_global()  # Output: Global x: 20

def modify_global():
    global x  # Declare that we're using the global x
    x = 30
    print(f"Modified x: {x}")

modify_global()  # Output: Modified x: 30
print(f"Global x after modification: {x}")  # Output: Global x after modification: 30
```

### Enclosing Scope (Nested Functions)
**Example:**
```python
def outer():
    x = "outer"
    
    def inner():
        nonlocal x  # Refer to x from enclosing scope
        x = "modified by inner"
        print(f"Inner: {x}")
    
    print(f"Before inner: {x}")
    inner()
    print(f"After inner: {x}")

outer()
# Output:
# Before inner: outer
# Inner: modified by inner
# After inner: modified by inner
```

### LEGB Rule Example
**Example:**
```python
x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(f"Local: {x}")
    
    inner()
    print(f"Enclosing: {x}")

outer()
print(f"Global: {x}")
# Output:
# Local: local
# Enclosing: enclosing
# Global: global
```

---

## 6. Lambda Functions

**Definition:** Anonymous, single-expression functions defined using the `lambda` keyword. Useful for simple operations.

**Syntax:**
```python
lambda arguments: expression
```

**Example:**
```python
# Basic lambda
square = lambda x: x ** 2
print(square(5))  # Output: 25

# Lambda with multiple arguments
add = lambda a, b: a + b
print(add(3, 7))  # Output: 10

# Using lambda with built-in functions
numbers = [1, 2, 3, 4, 5]

# map() - apply function to each element
squared = list(map(lambda x: x ** 2, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

# filter() - filter elements based on condition
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # Output: [2, 4]

# sorted() with custom key
people = [
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 25},
    {'name': 'Charlie', 'age': 35}
]
sorted_by_age = sorted(people, key=lambda p: p['age'])
print(sorted_by_age)
# Output: [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}]

# Lambda with conditional expression
max_of_two = lambda a, b: a if a > b else b
print(max_of_two(10, 20))  # Output: 20

# Lambda limitations (single expression only)
# For complex logic, use regular functions
```

---

## 7. Recursion

**Definition:** A function that calls itself to solve a problem by breaking it down into smaller subproblems.

**Structure:**
- Base case: Condition to stop recursion
- Recursive case: Function calls itself with modified arguments

**Example:**
```python
# Factorial
def factorial(n):
    """Calculate factorial using recursion"""
    # Base case
    if n <= 1:
        return 1
    # Recursive case
    return n * factorial(n - 1)

print(factorial(5))  # Output: 120 (5 * 4 * 3 * 2 * 1)

# Fibonacci sequence
def fibonacci(n):
    """Return the nth Fibonacci number"""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print([fibonacci(i) for i in range(8)])
# Output: [0, 1, 1, 2, 3, 5, 8, 13]

# Sum of list elements
def sum_list(numbers):
    """Sum list elements recursively"""
    if not numbers:  # Base case: empty list
        return 0
    return numbers[0] + sum_list(numbers[1:])  # Recursive case

print(sum_list([1, 2, 3, 4, 5]))  # Output: 15

# Countdown
def countdown(n):
    """Print countdown from n to 1"""
    if n <= 0:  # Base case
        print("Blast off!")
    else:
        print(n)
        countdown(n - 1)  # Recursive case

countdown(5)
# Output:
# 5
# 4
# 3
# 2
# 1
# Blast off!

# Binary search (efficient recursion)
def binary_search(arr, target, left=0, right=None):
    """Search for target in sorted array using recursion"""
    if right is None:
        right = len(arr) - 1
    
    # Base case: element not found
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    # Base case: element found
    if arr[mid] == target:
        return mid
    # Recursive cases
    elif arr[mid] > target:
        return binary_search(arr, target, left, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, right)

numbers = [1, 3, 5, 7, 9, 11, 13, 15]
print(binary_search(numbers, 7))   # Output: 3
print(binary_search(numbers, 10))  # Output: -1
```

---

## 8. Generators

**Definition:** Functions that use `yield` instead of `return` to produce a sequence of values lazily (one at a time), saving memory.

**Features:**
- Memory efficient (generates values on-the-fly)
- Maintains state between calls
- Can represent infinite sequences
- One-way iteration

**Example:**
```python
# Basic generator
def count_up_to(n):
    """Generate numbers from 1 to n"""
    count = 1
    while count <= n:
        yield count
        count += 1

# Using the generator
for num in count_up_to(5):
    print(num, end=' ')  # Output: 1 2 3 4 5
print()

# Generator vs List comparison
def get_squares_list(n):
    """Return list of squares (uses memory)"""
    return [i ** 2 for i in range(n)]

def get_squares_generator(n):
    """Generate squares (memory efficient)"""
    for i in range(n):
        yield i ** 2

# List uses memory immediately
squares_list = get_squares_list(5)
print(squares_list)  # Output: [0, 1, 4, 9, 16]

# Generator computes on-the-fly
squares_gen = get_squares_generator(5)
print(list(squares_gen))  # Output: [0, 1, 4, 9, 16]

# Infinite generator
def infinite_sequence():
    """Generate infinite sequence of numbers"""
    num = 0
    while True:
        yield num
        num += 1

# Use with caution - this is infinite!
gen = infinite_sequence()
print(next(gen))  # Output: 0
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2

# Fibonacci generator
def fibonacci_gen():
    """Generate Fibonacci sequence infinitely"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci_gen()
# Get first 10 Fibonacci numbers
print([next(fib) for _ in range(10)])
# Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# Generator expression (like list comprehension)
squares = (x ** 2 for x in range(5))
print(list(squares))  # Output: [0, 1, 4, 9, 16]

# Reading large files efficiently
def read_large_file(file_path):
    """Read file line by line (memory efficient)"""
    with open(file_path, 'r') as file:
        for line in file:
            yield line.strip()

# Use: for line in read_large_file('huge.txt'):
#          process(line)

# Generator with send() - advanced
def echo_generator():
    """Generator that can receive values"""
    value = None
    while True:
        value = yield value

gen = echo_generator()
next(gen)  # Prime the generator
print(gen.send("Hello"))  # Output: Hello
print(gen.send("World"))  # Output: World
```

---

## 9. Decorators

**Definition:** Functions that modify or enhance other functions without changing their code. They "wrap" another function.

**Syntax:**
```python
@decorator_name
def function():
    pass
```

**Example:**
```python
# Basic decorator
def my_decorator(func):
    """A simple decorator"""
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

say_hello()
# Output:
# Before function call
# Hello!
# After function call

# Decorator with arguments
def repeat(times):
    """Decorator that repeats function execution"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
# Output:
# Hello, Alice!
# Hello, Alice!
# Hello, Alice!

# Timer decorator
import time

def timer(func):
    """Measure function execution time"""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "Done"

slow_function()
# Output: slow_function took 1.0001 seconds

# Logger decorator
def logger(func):
    """Log function calls"""
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

add(5, 3)
# Output:
# Calling add with args=(5, 3), kwargs={}
# add returned 8

# Multiple decorators (applied bottom to top)
@timer
@logger
def multiply(a, b):
    return a * b

multiply(4, 5)
# Output:
# Calling multiply with args=(4, 5), kwargs={}
# multiply returned 20
# multiply took 0.0001 seconds

# Preserving function metadata with functools.wraps
from functools import wraps

def better_decorator(func):
    @wraps(func)  # Preserves original function's metadata
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@better_decorator
def documented_function():
    """This is a docstring"""
    pass

print(documented_function.__name__)  # Output: documented_function
print(documented_function.__doc__)   # Output: This is a docstring
```

---

## 10. Best Practices

### 1. Use Descriptive Names
```python
# Bad
def f(x, y):
    return x + y

# Good
def calculate_total(price, tax):
    return price + tax
```

### 2. Write Docstrings
```python
def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Args:
        length (float): The length of the rectangle
        width (float): The width of the rectangle
    
    Returns:
        float: The area of the rectangle
    
    Example:
        >>> calculate_area(5, 3)
        15
    """
    return length * width
```

### 3. Keep Functions Small and Focused
```python
# Bad - function does too much
def process_user_data(data):
    # validate
    # transform
    # save to database
    # send email
    # generate report
    pass

# Good - single responsibility
def validate_user_data(data):
    pass

def transform_user_data(data):
    pass

def save_user_to_database(data):
    pass
```

### 4. Use Type Hints (Python 3.5+)
```python
def greet(name: str, age: int) -> str:
    """Greet a person with their name and age"""
    return f"Hello {name}, you are {age} years old"

from typing import List, Dict, Optional

def process_items(items: List[int]) -> Dict[str, int]:
    """Process a list of items and return statistics"""
    return {
        'count': len(items),
        'sum': sum(items),
        'average': sum(items) / len(items) if items else 0
    }
```

### 5. Avoid Mutable Default Arguments
```python
# Bad - mutable default argument
def add_item(item, items=[]):  # Same list is reused!
    items.append(item)
    return items

# Good - use None as default
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### 6. Use *args and **kwargs Wisely
```python
# Good use case - wrapper function
def logged_function(*args, **kwargs):
    print(f"Called with args={args}, kwargs={kwargs}")
    return some_function(*args, **kwargs)

# Avoid - makes API unclear
def unclear_function(*args, **kwargs):  # What does this accept?
    pass
```

---

## Summary

| Concept | Purpose | Example |
|---------|---------|---------|
| **Basic Function** | Reusable code block | `def greet(): print('Hi')` |
| **Parameters** | Function inputs | `def add(a, b): return a+b` |
| **Return** | Function output | `return result` |
| **Default Args** | Optional parameters | `def greet(name='World')` |
| ***args** | Variable positional args | `def sum(*args)` |
| ****kwargs** | Variable keyword args | `def info(**kwargs)` |
| **Lambda** | Anonymous function | `lambda x: x*2` |
| **Recursion** | Self-calling function | `def fact(n): return 1 if n<=1 else n*fact(n-1)` |
| **Generator** | Lazy evaluation | `def gen(): yield value` |
| **Decorator** | Function modifier | `@decorator` |

---

## Quick Reference

```python
# Complete example showcasing multiple concepts
from functools import wraps

def log_calls(func):
    """Decorator to log function calls"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_calls
def process_data(data: list, *filters, normalize: bool = False, **options) -> dict:
    """
    Process data with optional filters and normalization.
    
    Args:
        data: Input data list
        *filters: Variable number of filter functions
        normalize: Whether to normalize data
        **options: Additional processing options
    
    Returns:
        Dictionary with processed results
    """
    result = data
    
    # Apply filters
    for filter_func in filters:
        result = filter(filter_func, result)
    
    result = list(result)
    
    # Normalize if requested
    if normalize and result:
        total = sum(result)
        result = [x / total for x in result]
    
    return {
        'data': result,
        'count': len(result),
        'options': options
    }

# Using the function
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = process_data(
    numbers,
    lambda x: x % 2 == 0,  # Filter: even numbers only
    normalize=True,
    method='standard'
)
print(result)
```
