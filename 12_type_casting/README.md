# Type Casting (Detailed)

Type casting (type conversion) is the process of converting a value from one data type to another. Python provides built-in constructors/functions to perform common conversions. Conversions can succeed, fail (raise `ValueError`/`TypeError`), or be lossy (e.g., converting `float` to `int` truncates the fractional part).

Below are common conversions with definitions, rules, and examples.

## Numeric conversions

- `int(x[, base])` — convert `x` to integer. If `x` is a float, it truncates toward zero. If `x` is a string, the string must represent an integer (use `base` for non-decimal strings).

Example:

```
int(3.9)        # -> 3 (truncates)
int('-10')      # -> -10
int('0b101', 2) # -> 5 (binary literal with base)
```

- `float(x)` — convert `x` to floating-point number. Strings must represent a float (or `nan`, `inf`).

Example:

```
float(2)        # -> 2.0
float('3.14')   # -> 3.14
```

- `complex(x [, y])` — create a complex number. `complex('1+2j')` or `complex(1, 2)`.

Example:

```
complex(2)         # -> (2+0j)
complex('1+2j')    # -> (1+2j)
```

## Text conversion

- `str(x)` — produce a human-readable string representation of `x`. Safe for printing and serialization of simple values.

Example:

```
str(10)       # -> '10'
str([1,2,3])  # -> '[1, 2, 3]'
```

## Boolean conversion

- `bool(x)` — convert value to `True` or `False` following Python's truthiness rules: empty sequences/collections, `0`, `0.0`, `None`, and `False` become `False`; most other values become `True`.

Example:

```
bool(0)         # -> False
bool('')        # -> False
bool('False')   # -> True (non-empty string)
```

## Collection conversions

- `list(iterable)` — produce a mutable list from an iterable (string becomes list of chars).
- `tuple(iterable)` — produce an immutable tuple copying values from iterable.
- `set(iterable)` — produce an unordered set of unique items.
- `frozenset(iterable)` — immutable set.
- `dict(mapping_or_iterable)` — build a dict either from another mapping or from an iterable of (key, value) pairs.

Examples:

```
list('abc')             # -> ['a', 'b', 'c']
tuple([1,2])            # -> (1, 2)
set([1,2,2])            # -> {1, 2}
dict([('a',1), ('b',2)])# -> {'a':1, 'b':2}
```

## Common rules & pitfalls

- Converting from `float` to `int` discards the fractional part; use `round()` if you need rounding.
- Converting non-numeric strings with `int()`/`float()` raises `ValueError`.
- `bool('False')` is `True` because any non-empty string is truthy.
- Converting a `list` to `dict` requires an iterable of key/value pairs (or two parallel lists via `zip`).

Example showing errors and safe patterns:

```
try:
    int('3.14')
except ValueError as e:
    print('cannot convert string with decimal to int directly')

# safe pattern: convert to float then to int (if intended)
int(float('3.14'))  # -> 3

# building dict from two lists
keys = ['a','b']
vals = [1,2]
dict(zip(keys, vals))  # -> {'a':1, 'b':2}
```

## Practical examples

- Convert user input (always string) to integer safely:

```
age_str = input('Age: ')
try:
    age = int(age_str)
except ValueError:
    print('Please enter a whole number')
```

- Convert list of numeric strings to list of ints:

```
nums = ['1','2','3']
nums_int = [int(x) for x in nums]
```

## Summary

- Use the built-in constructors for straightforward conversions, but validate input and be aware of lossy conversions and truthiness rules.
