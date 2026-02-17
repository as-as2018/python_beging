# Keywords and Identifiers

- Keywords: reserved words with special meaning (e.g., `if`, `for`, `def`). Can't be used as identifiers.
- Identifiers: names you give to variables, functions, classes. Rules: letters, digits, underscore; cannot start with digit.

Example:

```
def greet(name):  # def is keyword, greet is identifier
    print('Hi', name)

greet('Aman')
```

## Naming Conventions for Identifiers

Follow these common Python naming conventions (PEP 8) when creating identifiers:

- Alphanumeric (A-Z)

Examples:

```
# variables / functions
user_name = 'Aman'
def calculate_total(price, tax_rate):
    return price * (1 + tax_rate)

# class
class UserProfile:
    pass

# constant
MAX_RETRIES = 5

# internal
_cached_value = None
```

Guidelines:

- Choose descriptive names that convey purpose.
- Prefer readability over brevity.
- Avoid using Python keywords as identifiers.
- Use underscores to separate words in long names.
