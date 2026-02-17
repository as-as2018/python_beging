# Variables and Scope

Variables store values. Scope determines visibility:
- Local scope: inside a function
- Global scope: module-level

Example:

```
x = 10  # global
def fn():
    y = 5  # local
    print(x, y)

fn()
```
