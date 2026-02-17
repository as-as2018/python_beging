# Operators in Python

Definition:
- An operator is a symbol or keyword that tells Python to perform a specific operation on one or more operands (values or variables).

Categories with definitions and examples:

1) Arithmetic Operators
- Perform numeric calculations.

Example:

```
a = 7
b = 3
print('Addition', a + b)        # 10
print('Subtraction', a - b)     # 4
print('Multiplication', a * b)  # 21
print('Division', a / b)        # 2.333...
print('Floor div', a // b)      # 2
print('Modulus', a % b)         # 1
print('Exponent', a ** b)       # 343
```

2) Assignment Operators
- Assign values to variables; augmented forms combine operation + assignment.

Example:

```
x = 5
x += 2   # x = x + 2 -> 7
x *= 3   # x = x * 3 -> 21
```

3) Comparison (Relational) Operators
- Compare values and return `True` or `False`.

Example:

```
print(3 == 3)   # True
print(3 != 4)   # True
print(3 > 2)    # True
print(3 <= 3)   # True
```

4) Logical Operators
- Combine boolean expressions: `and`, `or`, `not`.

Example:

```
print(True and False)   # False
print(True or False)    # True
print(not True)         # False
# short-circuiting:
def f():
    print('called')
    return True
print(False and f())    # f() not called
```

5) Bitwise Operators
- Operate on integer binary representations: `&`, `|`, `^`, `~`, `<<`, `>>`.

Example:

```
print(5 & 3)   # 1  (0101 & 0011 -> 0001)
print(5 | 2)   # 7  (0101 | 0010 -> 0111)
print(5 << 1)  # 10 (shift left)
```

6) Membership Operators
- Test membership in sequences/collections: `in`, `not in`.

Example:

```
print('a' in 'cat')     # True
print(3 in [1,2,3])     # True
```

7) Identity Operators
- Test object identity (same object in memory): `is`, `is not`.

Example:

```
a = [1,2]
b = a
c = [1,2]
print(a is b)   # True (same object)
print(a is c)   # False (equal but different objects)
```

8) Ternary (Conditional) Operator
- Short form for simple conditional expressions: `x if cond else y`.

Example:

```
age = 18
status = 'adult' if age >= 18 else 'minor'
print(status)
```

9) Operator Precedence & Associativity
- Precedence determines order of evaluation; use parentheses to be explicit.
- Example: `*` has higher precedence than `+`, so `2 + 3 * 4` -> `2 + (3*4)` = 14.

10) Overloading & Customization
- Classes can implement special methods (dunder methods) to customize operator behavior: `__add__`, `__eq__`, `__lt__`, etc.

Example:

```
class Vec:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vec(self.x + other.x, self.y + other.y)
    def __repr__(self):
        return f'Vec({self.x}, {self.y})'

v1 = Vec(1,2)
v2 = Vec(3,4)
print(v1 + v2)  # Vec(4, 6)
```

Quick tips:
- Favor clear parentheses when expressions mix many operator types.
- Remember `and`/`or` short-circuit behavior—useful for guarding function calls.
- Avoid relying on identity (`is`) for value equality — use `==` unless you specifically need identity checks.
