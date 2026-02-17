# Data Types

Data types classify the kinds of values a program can work with. In Python they are commonly grouped into:

- Basic (primitive) data types — single-value types representing numbers, text, truth values, or absence of value.
- Collection data types — container types that hold multiple values (ordered/unordered, mutable/immutable).

## Basic Data Types

- `int`: integer numbers (e.g., -1, 0, 42)
- `float`: floating-point numbers (e.g., 3.14)
- `str`: text (string) (e.g., "hello")
- `bool`: truth values `True` or `False`
- `NoneType` (`None`): represents absence of a value

Example (basic types):

```
i = 3
f = 2.5
s = 'text'
b = True
n = None
print(type(i), type(f), type(s), type(b), type(n))
```

## Collection Data Types

- `list`: ordered, mutable sequence of items. Example: `[1, 2, 3]`
- `tuple`: ordered, immutable sequence. Example: `(1, 2)`
- `dict`: mapping of keys to values (unordered before 3.7, insertion-ordered from 3.7+). Example: `{'a': 1}`
- `set`: unordered collection of unique items. Example: `{1, 2, 3}`
- `frozenset`: immutable set

Examples (collections):

```
lst = [1, 2, 3]
tpl = (1, 2)
d = {'a': 1, 'b': 2}
s = {1, 2, 3}
fs = frozenset(s)

print('list[0]=', lst[0])
print('tuple slice=', tpl[:])
print('dict keys=', list(d.keys()))
print('2 in set?', 2 in s)
print('frozenset:', fs)
```

## Quick guidelines

- Use basic types for single values and collections for groups of values.
- Choose `list` when you need a mutable ordered sequence, `tuple` for fixed-size/immutable sequences.
- Use `dict` for key->value lookups, `set` for membership/uniqueness checks.
