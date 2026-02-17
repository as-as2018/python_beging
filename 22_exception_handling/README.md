# Exception Handling

**Definition:** Exception handling is a mechanism to handle runtime errors gracefully, allowing programs to continue execution or fail gracefully instead of crashing. Exceptions are events that disrupt the normal flow of a program.

---

## Table of Contents
1. [Try-Except Basics](#1-try-except-basics)
2. [Common Built-in Exceptions](#2-common-built-in-exceptions)
3. [Multiple Except Blocks](#3-multiple-except-blocks)
4. [Else Clause](#4-else-clause)
5. [Finally Clause](#5-finally-clause)
6. [Raising Exceptions](#6-raising-exceptions)
7. [Custom Exceptions](#7-custom-exceptions)
8. [Exception Chaining](#8-exception-chaining)
9. [Best Practices](#9-best-practices)
10. [Practical Examples](#10-practical-examples)

---

## 1. Try-Except Basics

**Definition:** The `try` block contains code that might raise an exception. The `except` block catches and handles the exception.

**Syntax:**
```python
try:
    # Code that might raise an exception
    risky_operation()
except ExceptionType:
    # Code to handle the exception
    handle_error()
```

**Example:**
```python
# Basic exception handling
try:
    number = int(input("Enter a number: "))
    result = 10 / number
    print(f"Result: {result}")
except ValueError:
    print("Error: Please enter a valid number")
except ZeroDivisionError:
    print("Error: Cannot divide by zero")

# Handling without specifying exception type (not recommended)
try:
    risky_code()
except:
    print("An error occurred")

# Capturing exception object
try:
    number = int("abc")
except ValueError as e:
    print(f"Error occurred: {e}")
    # Output: Error occurred: invalid literal for int() with base 10: 'abc'
```

---

## 2. Common Built-in Exceptions

**Definition:** Python has many built-in exception types for different error scenarios.

### Common Exceptions Table

| Exception | Description | Example Cause |
|-----------|-------------|---------------|
| `Exception` | Base class for all exceptions | Generic error |
| `ValueError` | Invalid value for operation | `int("abc")` |
| `TypeError` | Wrong type for operation | `"2" + 2` |
| `ZeroDivisionError` | Division by zero | `10 / 0` |
| `IndexError` | Index out of range | `list[10]` when list has 5 items |
| `KeyError` | Key not found in dictionary | `dict['nonexistent']` |
| `FileNotFoundError` | File doesn't exist | `open('missing.txt')` |
| `AttributeError` | Attribute doesn't exist | `obj.nonexistent_attr` |
| `NameError` | Variable not defined | Using undefined variable |
| `ImportError` | Module import failed | `import nonexistent_module` |
| `RuntimeError` | Generic runtime error | Various runtime issues |
| `MemoryError` | Out of memory | Large data allocation |
| `KeyboardInterrupt` | User interrupts execution | Ctrl+C |

**Example:**
```python
# ValueError
try:
    age = int("twenty")
except ValueError as e:
    print(f"ValueError: {e}")

# TypeError
try:
    result = "hello" + 5
except TypeError as e:
    print(f"TypeError: {e}")

# ZeroDivisionError
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"ZeroDivisionError: {e}")

# IndexError
try:
    numbers = [1, 2, 3]
    print(numbers[10])
except IndexError as e:
    print(f"IndexError: {e}")

# KeyError
try:
    person = {'name': 'Alice'}
    print(person['age'])
except KeyError as e:
    print(f"KeyError: {e}")

# FileNotFoundError
try:
    with open('nonexistent.txt', 'r') as f:
        content = f.read()
except FileNotFoundError as e:
    print(f"FileNotFoundError: {e}")

# AttributeError
try:
    text = "hello"
    text.append('!')  # strings don't have append
except AttributeError as e:
    print(f"AttributeError: {e}")
```

---

## 3. Multiple Except Blocks

**Definition:** You can have multiple `except` blocks to handle different exception types differently.

**Example:**
```python
# Multiple except blocks
def divide_numbers(a, b):
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
        return None
    except TypeError:
        print("Error: Both arguments must be numbers")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

print(divide_numbers(10, 2))    # Output: 5.0
print(divide_numbers(10, 0))    # Output: Error: Cannot divide by zero
print(divide_numbers(10, "5"))  # Output: Error: Both arguments must be numbers

# Handling multiple exceptions in one block
try:
    # Some code
    value = int(input("Enter number: "))
    result = 10 / value
except (ValueError, ZeroDivisionError) as e:
    print(f"Error: {e}")

# Order matters - specific before general
try:
    numbers = [1, 2, 3]
    print(numbers[10])
except IndexError:
    print("Index out of range")
except Exception:  # Catches any other exception
    print("Some other error occurred")
```

---

## 4. Else Clause

**Definition:** The `else` block executes only if no exception was raised in the `try` block.

**Syntax:**
```python
try:
    # Code that might raise exception
    pass
except ExceptionType:
    # Handle exception
    pass
else:
    # Executes if no exception occurred
    pass
```

**Example:**
```python
# Using else clause
def get_user_age():
    try:
        age = int(input("Enter your age: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None
    else:
        print("Input accepted successfully")
        return age

# File processing with else
try:
    with open('data.txt', 'r') as f:
        data = f.read()
except FileNotFoundError:
    print("File not found")
else:
    print(f"File read successfully. Length: {len(data)}")
    # Process data here

# Number processing
try:
    num = int("42")
except ValueError:
    print("Conversion failed")
else:
    print(f"Successfully converted: {num}")
    result = num * 2
    print(f"Result: {result}")
```

---

## 5. Finally Clause

**Definition:** The `finally` block always executes, whether an exception occurred or not. Used for cleanup operations.

**Syntax:**
```python
try:
    # Code that might raise exception
    pass
except ExceptionType:
    # Handle exception
    pass
finally:
    # Always executes (cleanup code)
    pass
```

**Example:**
```python
# Basic finally usage
try:
    file = open('data.txt', 'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found")
finally:
    # This always runs
    print("Cleanup: Attempting to close file")
    try:
        file.close()
    except:
        pass

# Database connection example
def query_database():
    connection = None
    try:
        connection = connect_to_database()
        result = connection.execute("SELECT * FROM users")
        return result
    except ConnectionError:
        print("Failed to connect to database")
        return None
    except Exception as e:
        print(f"Query failed: {e}")
        return None
    finally:
        if connection:
            connection.close()
            print("Database connection closed")

# Complete example with try-except-else-finally
def process_file(filename):
    file = None
    try:
        file = open(filename, 'r')
        data = file.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    except PermissionError:
        print(f"No permission to read '{filename}'")
        return None
    else:
        print("File read successfully")
        return data
    finally:
        if file:
            file.close()
            print("File closed")
```

---

## 6. Raising Exceptions

**Definition:** You can manually raise exceptions using the `raise` keyword.

**Syntax:**
```python
raise ExceptionType("Error message")
```

**Example:**
```python
# Raising built-in exceptions
def calculate_percentage(marks, total):
    if total == 0:
        raise ZeroDivisionError("Total marks cannot be zero")
    if marks < 0 or total < 0:
        raise ValueError("Marks and total must be positive")
    if marks > total:
        raise ValueError("Marks cannot exceed total")
    
    return (marks / total) * 100

# Using the function
try:
    percentage = calculate_percentage(85, 100)
    print(f"Percentage: {percentage}%")
except (ValueError, ZeroDivisionError) as e:
    print(f"Error: {e}")

# Validating input
def set_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    
    return age

try:
    user_age = set_age(25)
    print(f"Age set to: {user_age}")
except (TypeError, ValueError) as e:
    print(f"Invalid age: {e}")

# Re-raising exceptions
def process_data(data):
    try:
        result = complex_operation(data)
        return result
    except Exception as e:
        print(f"Logging error: {e}")
        raise  # Re-raise the same exception
```

---

## 7. Custom Exceptions

**Definition:** Create your own exception classes by inheriting from the `Exception` class or its subclasses.

**Syntax:**
```python
class CustomException(Exception):
    pass
```

**Example:**
```python
# Basic custom exception
class InvalidAgeError(Exception):
    """Raised when age is invalid"""
    pass

def set_age(age):
    if age < 0:
        raise InvalidAgeError("Age cannot be negative")
    if age > 150:
        raise InvalidAgeError("Age is unrealistically high")
    return age

try:
    set_age(-5)
except InvalidAgeError as e:
    print(f"Error: {e}")

# Custom exception with additional data
class InsufficientBalanceError(Exception):
    """Raised when account balance is insufficient"""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.message = f"Insufficient balance. Balance: ${balance}, Tried to withdraw: ${amount}"
        super().__init__(self.message)

class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance -= amount
        return self.balance

# Using custom exception
account = BankAccount(100)
try:
    account.withdraw(150)
except InsufficientBalanceError as e:
    print(f"Transaction failed: {e.message}")
    print(f"Current balance: ${e.balance}")

# Custom exception hierarchy
class DatabaseError(Exception):
    """Base exception for database errors"""
    pass

class ConnectionError(DatabaseError):
    """Database connection failed"""
    pass

class QueryError(DatabaseError):
    """Database query failed"""
    pass

class TransactionError(DatabaseError):
    """Database transaction failed"""
    pass

def execute_query(query):
    if not is_connected():
        raise ConnectionError("Not connected to database")
    try:
        result = run_query(query)
        return result
    except:
        raise QueryError(f"Query failed: {query}")

# Catching custom exceptions
try:
    execute_query("SELECT * FROM users")
except ConnectionError as e:
    print(f"Connection error: {e}")
except QueryError as e:
    print(f"Query error: {e}")
except DatabaseError as e:
    print(f"Database error: {e}")
```

---

## 8. Exception Chaining

**Definition:** Preserve the original exception while raising a new one using `raise ... from ...`.

**Example:**
```python
# Exception chaining with 'from'
def load_config(filename):
    try:
        with open(filename, 'r') as f:
            import json
            config = json.load(f)
            return config
    except FileNotFoundError as e:
        raise RuntimeError(f"Configuration file missing: {filename}") from e
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Invalid JSON in config file") from e

try:
    config = load_config('config.json')
except RuntimeError as e:
    print(f"Error: {e}")
    print(f"Caused by: {e.__cause__}")

# Suppress exception chaining with 'from None'
def get_user_data(user_id):
    try:
        data = database.get(user_id)
        return data
    except KeyError:
        raise ValueError(f"User {user_id} not found") from None

# Without 'from None', you'd see both exceptions
# With 'from None', only the new exception is shown
```

---

## 9. Best Practices

### 1. Be Specific with Exceptions
```python
# Bad - catches everything
try:
    value = int(user_input)
except:
    print("Error")

# Good - specific exception
try:
    value = int(user_input)
except ValueError:
    print("Please enter a valid number")
```

### 2. Don't Catch Exceptions You Can't Handle
```python
# Bad
try:
    critical_operation()
except Exception:
    pass  # Silently ignoring errors

# Good
try:
    critical_operation()
except SpecificError as e:
    log_error(e)
    notify_admin(e)
    raise  # Re-raise if you can't fully handle it
```

### 3. Use Finally for Cleanup
```python
# Good practice
def read_file(filename):
    f = None
    try:
        f = open(filename, 'r')
        return f.read()
    except FileNotFoundError:
        return None
    finally:
        if f:
            f.close()
```

### 4. Provide Meaningful Error Messages
```python
# Bad
raise ValueError("Invalid")

# Good
raise ValueError(f"Invalid age: {age}. Age must be between 0 and 150")
```

### 5. Don't Use Exceptions for Flow Control
```python
# Bad - using exceptions for normal flow
try:
    return my_dict[key]
except KeyError:
    return default_value

# Good - use methods designed for this
return my_dict.get(key, default_value)
```

### 6. Log Exceptions
```python
import logging

try:
    risky_operation()
except Exception as e:
    logging.error(f"Operation failed: {e}", exc_info=True)
    raise
```

---

## 10. Practical Examples

### Example 1: Input Validation Function
```python
def get_positive_integer(prompt):
    """Get a positive integer from user with validation"""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                raise ValueError("Number must be positive")
            return value
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Error: Please enter a valid number")
            else:
                print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user")
            return None

# Usage
age = get_positive_integer("Enter your age: ")
if age:
    print(f"Age entered: {age}")
```

### Example 2: Safe File Operations
```python
import os

class SafeFileOperations:
    @staticmethod
    def read_file(filename):
        """Safely read file with error handling"""
        try:
            if not os.path.exists(filename):
                raise FileNotFoundError(f"File '{filename}' not found")
            
            with open(filename, 'r', encoding='utf-8') as f:
                return f.read()
        except PermissionError:
            print(f"Error: No permission to read '{filename}'")
            return None
        except UnicodeDecodeError:
            print(f"Error: Cannot decode '{filename}' with UTF-8")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None
    
    @staticmethod
    def write_file(filename, content):
        """Safely write to file with error handling"""
        backup_created = False
        backup_file = f"{filename}.backup"
        
        try:
            # Create backup if file exists
            if os.path.exists(filename):
                import shutil
                shutil.copy2(filename, backup_file)
                backup_created = True
            
            # Write new content
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            
            # Remove backup on success
            if backup_created:
                os.remove(backup_file)
            
            return True
        except PermissionError:
            print(f"Error: No permission to write to '{filename}'")
            return False
        except Exception as e:
            print(f"Error writing file: {e}")
            # Restore backup if something went wrong
            if backup_created and os.path.exists(backup_file):
                import shutil
                shutil.copy2(backup_file, filename)
                print("Restored from backup")
            return False
        finally:
            # Clean up backup file if it still exists
            if backup_created and os.path.exists(backup_file):
                try:
                    os.remove(backup_file)
                except:
                    pass

# Usage
ops = SafeFileOperations()
content = ops.read_file('data.txt')
if content:
    print(content)
```

### Example 3: API Request Handler
```python
import time

class APIError(Exception):
    """Custom exception for API errors"""
    pass

class APIRequestHandler:
    def __init__(self, max_retries=3):
        self.max_retries = max_retries
    
    def make_request(self, url):
        """Make API request with retry logic"""
        for attempt in range(self.max_retries):
            try:
                # Simulate API call
                response = self._send_request(url)
                return self._process_response(response)
            
            except ConnectionError as e:
                if attempt < self.max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff
                    print(f"Connection failed. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    raise APIError("Max retries exceeded") from e
            
            except ValueError as e:
                # Don't retry on invalid data
                raise APIError(f"Invalid response: {e}") from e
            
            except Exception as e:
                raise APIError(f"Unexpected error: {e}") from e
    
    def _send_request(self, url):
        # Simulated API call
        pass
    
    def _process_response(self, response):
        # Process API response
        pass

# Usage
handler = APIRequestHandler(max_retries=3)
try:
    result = handler.make_request('https://api.example.com/data')
    print(f"Success: {result}")
except APIError as e:
    print(f"API request failed: {e}")
```

### Example 4: Context Manager with Exception Handling
```python
class DatabaseConnection:
    """Context manager for database operations"""
    
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
    
    def __enter__(self):
        try:
            self.connection = self.connect(self.db_name)
            return self.connection
        except Exception as e:
            raise ConnectionError(f"Failed to connect to {self.db_name}") from e
    
    def __exit__(self, exc_type, exc_value, traceback):
        try:
            if self.connection:
                if exc_type is None:
                    # No exception, commit changes
                    self.connection.commit()
                else:
                    # Exception occurred, rollback
                    self.connection.rollback()
                    print(f"Transaction rolled back due to: {exc_value}")
                
                self.connection.close()
        except Exception as e:
            print(f"Error closing connection: {e}")
        
        # Return False to propagate exception, True to suppress
        return False
    
    def connect(self, db_name):
        # Simulated connection
        print(f"Connecting to {db_name}")
        return "connection_object"

# Usage
try:
    with DatabaseConnection('mydb') as db:
        # Perform database operations
        db.execute("INSERT INTO users VALUES (...)")
        # If an exception occurs here, it will be rolled back
except ConnectionError as e:
    print(f"Database error: {e}")
```

### Example 5: Validation Framework
```python
class ValidationError(Exception):
    """Custom exception for validation errors"""
    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")

class Validator:
    @staticmethod
    def validate_email(email):
        if '@' not in email or '.' not in email:
            raise ValidationError('email', 'Invalid email format')
        return email
    
    @staticmethod
    def validate_age(age):
        try:
            age = int(age)
        except ValueError:
            raise ValidationError('age', 'Age must be a number')
        
        if age < 0:
            raise ValidationError('age', 'Age cannot be negative')
        if age > 150:
            raise ValidationError('age', 'Age is unrealistic')
        
        return age
    
    @staticmethod
    def validate_username(username):
        if len(username) < 3:
            raise ValidationError('username', 'Username must be at least 3 characters')
        if not username.isalnum():
            raise ValidationError('username', 'Username must be alphanumeric')
        return username

def create_user(username, email, age):
    """Create user with validation"""
    errors = []
    
    try:
        username = Validator.validate_username(username)
    except ValidationError as e:
        errors.append(str(e))
    
    try:
        email = Validator.validate_email(email)
    except ValidationError as e:
        errors.append(str(e))
    
    try:
        age = Validator.validate_age(age)
    except ValidationError as e:
        errors.append(str(e))
    
    if errors:
        raise ValidationError('user', ', '.join(errors))
    
    return {
        'username': username,
        'email': email,
        'age': age
    }

# Usage
try:
    user = create_user('ab', 'invalid-email', 'twenty')
    print(f"User created: {user}")
except ValidationError as e:
    print(f"Validation failed: {e}")
```

### Example 6: Graceful Degradation
```python
class FeatureUnavailableError(Exception):
    """Feature is not available"""
    pass

class Service:
    def __init__(self):
        self.cache_available = True
        self.database_available = True
    
    def get_data(self, key):
        """Get data with fallback mechanism"""
        # Try cache first
        try:
            if not self.cache_available:
                raise FeatureUnavailableError("Cache unavailable")
            return self._get_from_cache(key)
        except FeatureUnavailableError:
            print("Cache miss, trying database...")
        except Exception as e:
            print(f"Cache error: {e}, falling back to database...")
        
        # Fallback to database
        try:
            if not self.database_available:
                raise FeatureUnavailableError("Database unavailable")
            return self._get_from_database(key)
        except FeatureUnavailableError:
            print("Database unavailable, using default...")
        except Exception as e:
            print(f"Database error: {e}, using default...")
        
        # Final fallback to default
        return self._get_default(key)
    
    def _get_from_cache(self, key):
        # Simulated cache lookup
        raise Exception("Cache error")
    
    def _get_from_database(self, key):
        # Simulated database lookup
        return f"data_for_{key}"
    
    def _get_default(self, key):
        return f"default_value_for_{key}"

# Usage
service = Service()
data = service.get_data('user_123')
print(f"Retrieved: {data}")
```

---

## Summary Table

| Concept | Syntax | Purpose |
|---------|--------|---------|
| **Try-Except** | `try: ... except Exception:` | Catch and handle exceptions |
| **Multiple Except** | `except (Error1, Error2):` | Handle multiple exception types |
| **Else** | `try: ... except: ... else:` | Execute if no exception |
| **Finally** | `try: ... finally:` | Always execute (cleanup) |
| **Raise** | `raise ValueError("msg")` | Manually raise exception |
| **Custom Exception** | `class MyError(Exception):` | Create custom exception |
| **Exception Chaining** | `raise ... from ...` | Preserve original exception |
| **Re-raise** | `raise` | Re-raise caught exception |

---

## Best Practices Summary

1. ✅ **Be specific** - Catch specific exceptions, not generic `Exception`
2. ✅ **Provide context** - Include meaningful error messages
3. ✅ **Use finally** - For cleanup operations
4. ✅ **Don't silence errors** - Avoid empty `except` blocks
5. ✅ **Log exceptions** - Keep track of errors for debugging
6. ✅ **Clean up resources** - Use `finally` or context managers
7. ✅ **Create custom exceptions** - For domain-specific errors
8. ✅ **Don't catch what you can't handle** - Re-raise if needed
9. ✅ **Validate early** - Raise exceptions for invalid input
10. ✅ **Document exceptions** - Specify what exceptions your functions raise
