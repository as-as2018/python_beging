# Collection Data Types

Python provides several built-in collection data types and specialized container types in the `collections` module for efficient data handling.

---

## Built-in Collection Data Types

### 1. **List**
**Definition:** An ordered, mutable sequence that can contain elements of different types.

**Features:**
- Ordered (maintains insertion order)
- Mutable (can be modified after creation)
- Allows duplicate elements
- Indexed access (zero-based)

**Example:**
```python
# Creating a list
fruits = ['apple', 'banana', 'cherry']
numbers = [1, 2, 3, 4, 5]

# Accessing elements
print(fruits[0])  # Output: apple

# Modifying elements
fruits[1] = 'blueberry'
print(fruits)  # Output: ['apple', 'blueberry', 'cherry']

# Adding elements
fruits.append('date')
print(fruits)  # Output: ['apple', 'blueberry', 'cherry', 'date']

# List methods
numbers.insert(2, 10)  # Insert 10 at index 2
numbers.remove(3)      # Remove first occurrence of 3
numbers.sort()         # Sort in ascending order
print(numbers)         # Output: [1, 2, 4, 5, 10]
```

---

### 2. **Tuple**
**Definition:** An ordered, immutable sequence that can contain elements of different types.

**Features:**
- Ordered (maintains insertion order)
- Immutable (cannot be modified after creation)
- Faster than lists
- Can be used as dictionary keys

**Example:**
```python
# Creating a tuple
coordinates = (10, 20)
person = ('John', 25, 'Engineer')

# Accessing elements
print(coordinates[0])  # Output: 10
print(person[1])       # Output: 25

# Tuple unpacking
x, y = coordinates
print(f"x={x}, y={y}")  # Output: x=10, y=20

# Tuples are immutable
# coordinates[0] = 15  # This will raise TypeError

# Single element tuple (note the comma)
single = (42,)
print(type(single))  # Output: <class 'tuple'>
```

---

### 3. **Dictionary (dict)**
**Definition:** An unordered collection of key-value pairs where keys are unique.

**Features:**
- Stores data as key-value pairs
- Keys must be immutable (strings, numbers, tuples)
- Values can be of any type
- Fast lookup by key

**Example:**
```python
# Creating a dictionary
student = {
    'name': 'Alice',
    'age': 20,
    'grade': 'A'
}

# Accessing values
print(student['name'])  # Output: Alice

# Adding/modifying entries
student['city'] = 'New York'
student['age'] = 21

# Dictionary methods
print(student.keys())    # Output: dict_keys(['name', 'age', 'grade', 'city'])
print(student.values())  # Output: dict_values(['Alice', 21, 'A', 'New York'])
print(student.items())   # Output: dict_items([('name', 'Alice'), ...])

# Safe access with get()
print(student.get('phone', 'Not available'))  # Output: Not available

# Removing entries
del student['city']
print(student)
```

---

### 4. **Set**
**Definition:** An unordered collection of unique elements.

**Features:**
- Unordered (no indexing)
- Mutable
- Contains only unique elements (no duplicates)
- Supports mathematical set operations

**Example:**
```python
# Creating a set
colors = {'red', 'green', 'blue'}
numbers = {1, 2, 3, 3, 4, 4, 5}  # Duplicates automatically removed
print(numbers)  # Output: {1, 2, 3, 4, 5}

# Adding elements
colors.add('yellow')
print(colors)  # Output: {'red', 'green', 'blue', 'yellow'}

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1 | set2)  # Union: {1, 2, 3, 4, 5, 6}
print(set1 & set2)  # Intersection: {3, 4}
print(set1 - set2)  # Difference: {1, 2}
print(set1 ^ set2)  # Symmetric difference: {1, 2, 5, 6}

# Checking membership
print(2 in set1)  # Output: True
```

---

### 5. **Frozenset**
**Definition:** An immutable version of a set.

**Features:**
- Unordered
- Immutable (cannot be modified after creation)
- Can be used as dictionary keys
- Supports set operations

**Example:**
```python
# Creating a frozenset
fs = frozenset([1, 2, 3, 4])
print(fs)  # Output: frozenset({1, 2, 3, 4})

# Frozensets are immutable
# fs.add(5)  # This will raise AttributeError

# Can be used as dictionary keys
dict_with_frozenset = {
    frozenset([1, 2]): 'First',
    frozenset([3, 4]): 'Second'
}
print(dict_with_frozenset)

# Set operations work
fs1 = frozenset([1, 2, 3])
fs2 = frozenset([3, 4, 5])
print(fs1 | fs2)  # Output: frozenset({1, 2, 3, 4, 5})
```

---

## Collections Module - Specialized Data Types

The `collections` module provides specialized container data types.

### 6. **Counter**
**Definition:** A dictionary subclass for counting hashable objects.

**Features:**
- Counts occurrences of elements
- Most common elements can be easily retrieved
- Supports arithmetic operations

**Example:**
```python
from collections import Counter

# Counting elements
words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
counter = Counter(words)
print(counter)  # Output: Counter({'apple': 3, 'banana': 2, 'orange': 1})

# Most common elements
print(counter.most_common(2))  # Output: [('apple', 3), ('banana', 2)]

# Accessing counts
print(counter['apple'])  # Output: 3
print(counter['grape'])  # Output: 0 (doesn't raise error)

# Counter arithmetic
c1 = Counter(['a', 'b', 'c', 'a'])
c2 = Counter(['a', 'b', 'd'])
print(c1 + c2)  # Output: Counter({'a': 3, 'b': 2, 'c': 1, 'd': 1})
print(c1 - c2)  # Output: Counter({'c': 1, 'a': 1})
```

---

### 7. **defaultdict**
**Definition:** A dictionary subclass that provides default values for missing keys.

**Features:**
- Automatically creates default values for missing keys
- Avoids KeyError exceptions
- Useful for grouping and counting

**Example:**
```python
from collections import defaultdict

# With list as default factory
dd_list = defaultdict(list)
dd_list['colors'].append('red')
dd_list['colors'].append('blue')
dd_list['numbers'].append(1)
print(dd_list)  # Output: defaultdict(<class 'list'>, {'colors': ['red', 'blue'], 'numbers': [1]})

# With int as default factory (useful for counting)
dd_int = defaultdict(int)
words = ['apple', 'banana', 'apple', 'orange']
for word in words:
    dd_int[word] += 1
print(dd_int)  # Output: defaultdict(<class 'int'>, {'apple': 2, 'banana': 1, 'orange': 1})

# Grouping data
dd_group = defaultdict(list)
students = [('Alice', 'A'), ('Bob', 'B'), ('Charlie', 'A'), ('David', 'B')]
for name, grade in students:
    dd_group[grade].append(name)
print(dd_group)  # Output: defaultdict(<class 'list'>, {'A': ['Alice', 'Charlie'], 'B': ['Bob', 'David']})
```

---

### 8. **deque** (Double-Ended Queue)
**Definition:** A list-like container with fast appends and pops from both ends.

**Features:**
- Fast O(1) append and pop from both ends
- Thread-safe
- Can be used as a stack or queue
- Supports rotation

**Example:**
```python
from collections import deque

# Creating a deque
dq = deque([1, 2, 3])
print(dq)  # Output: deque([1, 2, 3])

# Adding elements
dq.append(4)        # Add to right: deque([1, 2, 3, 4])
dq.appendleft(0)    # Add to left: deque([0, 1, 2, 3, 4])

# Removing elements
dq.pop()            # Remove from right: returns 4
dq.popleft()        # Remove from left: returns 0
print(dq)           # Output: deque([1, 2, 3])

# Rotation
dq.rotate(1)        # Rotate right by 1: deque([3, 1, 2])
dq.rotate(-1)       # Rotate left by 1: deque([1, 2, 3])

# MaxLen deque (circular buffer)
circular = deque(maxlen=3)
for i in range(5):
    circular.append(i)
    print(circular)  # Automatically removes oldest when full
# Output: deque([2, 3, 4], maxlen=3)
```

---

### 9. **namedtuple**
**Definition:** A factory function for creating tuple subclasses with named fields.

**Features:**
- Immutable like tuples
- Fields accessible by name and index
- More readable than regular tuples
- Less memory than classes

**Example:**
```python
from collections import namedtuple

# Creating a namedtuple type
Point = namedtuple('Point', ['x', 'y'])
Person = namedtuple('Person', 'name age city')  # Can use string with spaces

# Creating instances
p = Point(10, 20)
person = Person('Alice', 25, 'New York')

# Accessing by name
print(p.x, p.y)  # Output: 10 20
print(person.name)  # Output: Alice

# Accessing by index
print(p[0], p[1])  # Output: 10 20

# Unpacking
x, y = p
print(f"x={x}, y={y}")  # Output: x=10, y=20

# Named tuples are immutable
# person.age = 26  # This will raise AttributeError

# Converting to dictionary
print(person._asdict())  # Output: {'name': 'Alice', 'age': 25, 'city': 'New York'}

# Replacing values (creates new instance)
person2 = person._replace(age=26)
print(person2)  # Output: Person(name='Alice', age=26, city='New York')
```

---

### 10. **OrderedDict**
**Definition:** A dictionary subclass that remembers the order of key insertion.

**Note:** Since Python 3.7+, regular dictionaries maintain insertion order, making OrderedDict less critical. However, it still has unique features.

**Features:**
- Maintains insertion order
- Can be reordered efficiently
- Supports equality comparison considering order

**Example:**
```python
from collections import OrderedDict

# Creating an OrderedDict
od = OrderedDict()
od['banana'] = 3
od['apple'] = 4
od['pear'] = 1
print(od)  # Output: OrderedDict([('banana', 3), ('apple', 4), ('pear', 1)])

# Moving items to end
od.move_to_end('apple')
print(od)  # Output: OrderedDict([('banana', 3), ('pear', 1), ('apple', 4)])

# Moving items to beginning
od.move_to_end('pear', last=False)
print(od)  # Output: OrderedDict([('pear', 1), ('banana', 3), ('apple', 4)])

# Equality comparison (considers order)
od1 = OrderedDict([('a', 1), ('b', 2)])
od2 = OrderedDict([('b', 2), ('a', 1)])
print(od1 == od2)  # Output: False (different order)

# Pop items
od.popitem(last=True)   # Remove last item
od.popitem(last=False)  # Remove first item
```

---

### 11. **ChainMap**
**Definition:** A class for combining multiple dictionaries or mappings into a single view.

**Features:**
- Groups multiple dictionaries
- Searches through all dictionaries
- Updates only affect the first dictionary
- Useful for nested scopes

**Example:**
```python
from collections import ChainMap

# Creating ChainMap
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
dict3 = {'c': 5, 'd': 6}

chain = ChainMap(dict1, dict2, dict3)
print(chain)  # Output: ChainMap({'a': 1, 'b': 2}, {'b': 3, 'c': 4}, {'c': 5, 'd': 6})

# Accessing values (searches left to right)
print(chain['a'])  # Output: 1 (from dict1)
print(chain['b'])  # Output: 2 (from dict1, not dict2)
print(chain['c'])  # Output: 4 (from dict2, not dict3)
print(chain['d'])  # Output: 6 (from dict3)

# Updating (only affects first dictionary)
chain['b'] = 10
print(dict1)  # Output: {'a': 1, 'b': 10}
print(dict2)  # Output: {'b': 3, 'c': 4} (unchanged)

# Adding new mapping
dict4 = {'e': 7}
chain = chain.new_child(dict4)
print(chain['e'])  # Output: 7

# Use case: Simulating nested scopes
defaults = {'color': 'red', 'user': 'guest'}
environ = {'user': 'admin'}
combined = ChainMap(environ, defaults)
print(combined['user'])   # Output: admin (from environ)
print(combined['color'])  # Output: red (from defaults)
```

---

## Quick Comparison

| Type | Ordered | Mutable | Duplicates | Indexed | Use Case |
|------|---------|---------|------------|---------|----------|
| **list** | ✓ | ✓ | ✓ | ✓ | General purpose sequence |
| **tuple** | ✓ | ✗ | ✓ | ✓ | Immutable sequence, dict keys |
| **dict** | ✓* | ✓ | ✗ (keys) | ✗ | Key-value mapping |
| **set** | ✗ | ✓ | ✗ | ✗ | Unique elements, set operations |
| **frozenset** | ✗ | ✗ | ✗ | ✗ | Immutable set, dict keys |
| **Counter** | ✗ | ✓ | N/A | ✗ | Counting occurrences |
| **defaultdict** | ✓* | ✓ | ✗ (keys) | ✗ | Dict with default values |
| **deque** | ✓ | ✓ | ✓ | ✓ | Fast both-end operations |
| **namedtuple** | ✓ | ✗ | ✓ | ✓ | Readable immutable records |
| **OrderedDict** | ✓ | ✓ | ✗ (keys) | ✗ | Dict with order manipulation |
| **ChainMap** | ✗ | ✓ | ✗ (keys) | ✗ | Multiple dict views |

*Ordered as of Python 3.7+

---

## When to Use Which?

- **list**: Default choice for ordered collections
- **tuple**: When you need immutability or dict keys
- **dict**: Key-value associations
- **set**: Unique elements, membership testing, set operations
- **frozenset**: Immutable sets, set as dict keys
- **Counter**: Counting, frequency analysis
- **defaultdict**: Avoiding KeyError, grouping data
- **deque**: Queue/stack operations, sliding window
- **namedtuple**: Lightweight data structures with named fields
- **OrderedDict**: When order manipulation is needed
- **ChainMap**: Nested scopes, configuration hierarchies
