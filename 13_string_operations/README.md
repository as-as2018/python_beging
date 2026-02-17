# Strings: Operations & Methods

Definition:
- A string (`str`) is an immutable sequence of Unicode characters used to represent text.

Basic properties:
- Immutable: operations produce new strings; original string is unchanged.

Literals and escapes:

```
# single, double, triple quotes
single = 'hello'
double = "hello"
multi = '''line1
line2'''

# escape sequences
path = 'C:\\Users\\Aman'
raw = r'C:\Users\Aman'  # raw string, backslashes not escaped
```

Common operations:

- Concatenation: `+`
- Repetition: `*`
- Membership: `'sub' in s`
- Indexing: `s[0]`, negative indices allowed `s[-1]`
- Slicing: `s[start:stop]`, `s[start:stop:step]`

Examples:

```
s = ' Hello World '
print('concat:', 'Hi ' + s.strip())
print('repeat:', 'ha' * 3)
print('in?', 'World' in s)
print('first char:', s[1])
print('slice:', s.strip()[0:5])
print('every 2nd char:', s[1:11:2])
```

Common methods (useful):

- `s.strip()/lstrip()/rstrip()` — remove whitespace
- `s.split(sep=None, maxsplit=-1)` — split into list
- `sep.join(iterable)` — join iterable into string (use for efficient concatenation)
- `s.replace(old, new, count=-1)` — replace substrings
- `s.find(sub)` / `s.index(sub)` — search (index raises ValueError)
- `s.startswith(prefix)` / `s.endswith(suffix)`
- `s.lower()` / `s.upper()` / `s.title()` / `s.capitalize()`
- `s.count(sub)` — occurrences
- `s.isalpha()` / `s.isdigit()` / `s.isspace()` — tests

Examples of methods and idioms:

```
s = '  Alice,Bob,Charlie  '
names = s.strip().split(',')        # ['Alice','Bob','Charlie']
csv = ','.join([n.strip() for n in names])
print(csv)

greeting = 'Hello {name}, score={score:.2f}'.format(name='Aman', score=93.456)
f = f"Hello {names[0]}"
print(greeting)
print(f)

print('replace:', 'a-b-a'.replace('a','x',1))
print('find:', 'hello'.find('l'))
```

Slicing details:

```
text = 'abcdefg'
print(text[2:5])    # 'cde'
print(text[:3])     # 'abc'
print(text[3:])     # 'defg'
print(text[-3:])    # 'efg'
print(text[::-1])   # reversed 'gfedcba'
```

Performance tip:
- Avoid repeated `+=` concatenation in loops; collect parts and use `''.join(parts)` for efficiency.

Encoding / bytes:

```
s = 'café'
b = s.encode('utf-8')   # -> bytes
print(b)
print(b.decode('utf-8'))
```

Immutability example (why strings are immutable):

```
s = 'hello'
try:
	s[0] = 'H'
except TypeError:
	print('strings are immutable; create a new string instead')

s2 = 'H' + s[1:]
print(s2)
```

Useful patterns:

- Normalize text before comparison: `s.strip().lower()`
- Use `join` for efficient concatenation of many pieces.
- Prefer f-strings for readable formatting (Python 3.6+).
