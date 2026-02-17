# Control Statements

If variants: `if`, `if/else`, `elif`, nested `if`. Python 3.10+ has `match` (pattern matching).

Example:

```
x = 5
if x > 0:
    print('positive')
elif x == 0:
    print('zero')
else:
    print('negative')

# match example (3.10+)
match x:
    case 0:
        print('zero')
    case _:
        print('non-zero')
```
