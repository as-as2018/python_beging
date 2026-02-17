# Math Module

**Definition:** The `math` module provides access to mathematical functions and constants defined by the C standard. It includes functions for basic arithmetic, trigonometry, logarithms, and more.

**Import:**
```python
import math
```

---

## Table of Contents
1. [Mathematical Constants](#1-mathematical-constants)
2. [Number Theory & Representation](#2-number-theory--representation)
3. [Power & Logarithmic Functions](#3-power--logarithmic-functions)
4. [Trigonometric Functions](#4-trigonometric-functions)
5. [Hyperbolic Functions](#5-hyperbolic-functions)
6. [Angular Conversion](#6-angular-conversion)
7. [Special Functions](#7-special-functions)
8. [Comparison & Testing](#8-comparison--testing)
9. [Practical Examples](#9-practical-examples)

---

## 1. Mathematical Constants

### math.pi
**Definition:** The mathematical constant π (pi), the ratio of a circle's circumference to its diameter.

**Value:** 3.141592653589793

**Example:**
```python
import math

# Calculate circumference
radius = 5
circumference = 2 * math.pi * radius
print(f"Circumference: {circumference}")  # Output: 31.41592653589793

# Calculate area
area = math.pi * radius ** 2
print(f"Area: {area}")  # Output: 78.53981633974483
```

### math.e
**Definition:** The mathematical constant e (Euler's number), the base of natural logarithms.

**Value:** 2.718281828459045

**Example:**
```python
import math

print(f"e = {math.e}")  # Output: 2.718281828459045

# Natural exponential growth
initial = 100
rate = 0.05
time = 10
result = initial * math.e ** (rate * time)
print(f"Growth: {result}")  # Output: 164.87212707001282
```

### math.tau
**Definition:** The mathematical constant τ (tau) = 2π, representing one full turn in radians.

**Value:** 6.283185307179586

**Example:**
```python
import math

print(f"tau = {math.tau}")  # Output: 6.283185307179586
print(f"tau = 2*pi: {math.tau == 2 * math.pi}")  # Output: True

# One full rotation
angle_full_turn = math.tau
print(f"Full turn in radians: {angle_full_turn}")
```

### math.inf
**Definition:** Floating-point positive infinity.

**Example:**
```python
import math

print(math.inf)  # Output: inf
print(math.inf > 1000000)  # Output: True
print(math.inf + 1)  # Output: inf

# Use in comparisons
max_value = max(10, 20, -math.inf, 30)
print(max_value)  # Output: 30
```

### math.nan
**Definition:** Floating-point "Not a Number" (NaN) value.

**Example:**
```python
import math

print(math.nan)  # Output: nan
print(math.nan == math.nan)  # Output: False (NaN is never equal to itself)
print(math.isnan(math.nan))  # Output: True
```

---

## 2. Number Theory & Representation

### math.ceil()
**Definition:** Returns the smallest integer greater than or equal to x (rounds up).

**Syntax:** `math.ceil(x)`

**Example:**
```python
import math

print(math.ceil(4.2))    # Output: 5
print(math.ceil(4.8))    # Output: 5
print(math.ceil(-4.2))   # Output: -4
print(math.ceil(5.0))    # Output: 5
```

### math.floor()
**Definition:** Returns the largest integer less than or equal to x (rounds down).

**Syntax:** `math.floor(x)`

**Example:**
```python
import math

print(math.floor(4.2))   # Output: 4
print(math.floor(4.8))   # Output: 4
print(math.floor(-4.2))  # Output: -5
print(math.floor(5.0))   # Output: 5
```

### math.trunc()
**Definition:** Returns the integer part of x by removing the fractional part.

**Syntax:** `math.trunc(x)`

**Example:**
```python
import math

print(math.trunc(4.2))   # Output: 4
print(math.trunc(4.8))   # Output: 4
print(math.trunc(-4.2))  # Output: -4
print(math.trunc(-4.8))  # Output: -4
```

### math.fabs()
**Definition:** Returns the absolute value of x as a float.

**Syntax:** `math.fabs(x)`

**Example:**
```python
import math

print(math.fabs(-5.5))   # Output: 5.5
print(math.fabs(5.5))    # Output: 5.5
print(math.fabs(-10))    # Output: 10.0
```

### math.factorial()
**Definition:** Returns the factorial of x (x!).

**Syntax:** `math.factorial(x)`

**Example:**
```python
import math

print(math.factorial(5))   # Output: 120 (5 * 4 * 3 * 2 * 1)
print(math.factorial(0))   # Output: 1
print(math.factorial(10))  # Output: 3628800

# Combinations formula: C(n, k) = n! / (k! * (n-k)!)
def combinations(n, k):
    return math.factorial(n) // (math.factorial(k) * math.factorial(n - k))

print(combinations(5, 2))  # Output: 10
```

### math.gcd()
**Definition:** Returns the greatest common divisor of a and b.

**Syntax:** `math.gcd(a, b)`

**Example:**
```python
import math

print(math.gcd(48, 18))   # Output: 6
print(math.gcd(100, 50))  # Output: 50
print(math.gcd(17, 13))   # Output: 1 (coprime)

# Simplify fraction
numerator, denominator = 48, 18
gcd = math.gcd(numerator, denominator)
print(f"{numerator}/{denominator} = {numerator//gcd}/{denominator//gcd}")
# Output: 48/18 = 8/3
```

### math.lcm()
**Definition:** Returns the least common multiple of arguments (Python 3.9+).

**Syntax:** `math.lcm(*integers)`

**Example:**
```python
import math

print(math.lcm(4, 6))      # Output: 12
print(math.lcm(12, 18))    # Output: 36
print(math.lcm(3, 5, 7))   # Output: 105
```

### math.modf()
**Definition:** Returns the fractional and integer parts of x as a tuple.

**Syntax:** `math.modf(x)`

**Example:**
```python
import math

frac, integer = math.modf(4.75)
print(f"Fractional: {frac}, Integer: {integer}")
# Output: Fractional: 0.75, Integer: 4.0

frac, integer = math.modf(-4.75)
print(f"Fractional: {frac}, Integer: {integer}")
# Output: Fractional: -0.75, Integer: -4.0
```

### math.frexp()
**Definition:** Returns mantissa and exponent of x as (m, e) where x = m * 2^e.

**Syntax:** `math.frexp(x)`

**Example:**
```python
import math

mantissa, exponent = math.frexp(8)
print(f"8 = {mantissa} * 2^{exponent}")
# Output: 8 = 0.5 * 2^4

mantissa, exponent = math.frexp(10)
print(f"10 = {mantissa} * 2^{exponent}")
# Output: 10 = 0.625 * 2^4
```

---

## 3. Power & Logarithmic Functions

### math.sqrt()
**Definition:** Returns the square root of x.

**Syntax:** `math.sqrt(x)`

**Example:**
```python
import math

print(math.sqrt(16))     # Output: 4.0
print(math.sqrt(2))      # Output: 1.4142135623730951
print(math.sqrt(100))    # Output: 10.0

# Pythagorean theorem: c = √(a² + b²)
a, b = 3, 4
c = math.sqrt(a**2 + b**2)
print(f"Hypotenuse: {c}")  # Output: 5.0
```

### math.pow()
**Definition:** Returns x raised to the power y.

**Syntax:** `math.pow(x, y)`

**Example:**
```python
import math

print(math.pow(2, 3))    # Output: 8.0
print(math.pow(5, 2))    # Output: 25.0
print(math.pow(2, 0.5))  # Output: 1.4142135623730951 (square root)
print(math.pow(27, 1/3)) # Output: 3.0 (cube root)
```

### math.exp()
**Definition:** Returns e raised to the power x (e^x).

**Syntax:** `math.exp(x)`

**Example:**
```python
import math

print(math.exp(0))       # Output: 1.0
print(math.exp(1))       # Output: 2.718281828459045 (e)
print(math.exp(2))       # Output: 7.38905609893065

# Compound interest: A = P * e^(rt)
principal = 1000
rate = 0.05
time = 10
amount = principal * math.exp(rate * time)
print(f"Amount: ${amount:.2f}")  # Output: Amount: $1648.72
```

### math.log()
**Definition:** Returns the natural logarithm (base e) of x. With optional base argument, returns log_base(x).

**Syntax:** `math.log(x, [base])`

**Example:**
```python
import math

print(math.log(math.e))     # Output: 1.0
print(math.log(10))         # Output: 2.302585092994046
print(math.log(8, 2))       # Output: 3.0 (log base 2)
print(math.log(1000, 10))   # Output: 3.0 (log base 10)

# Solve exponential equation: e^x = 10
x = math.log(10)
print(f"e^{x} = 10")  # Output: e^2.302585092994046 = 10
```

### math.log10()
**Definition:** Returns the base-10 logarithm of x.

**Syntax:** `math.log10(x)`

**Example:**
```python
import math

print(math.log10(10))      # Output: 1.0
print(math.log10(100))     # Output: 2.0
print(math.log10(1000))    # Output: 3.0

# Magnitude/order of number
number = 45678
magnitude = math.floor(math.log10(number)) + 1
print(f"{number} has {magnitude} digits")  # Output: 45678 has 5 digits
```

### math.log2()
**Definition:** Returns the base-2 logarithm of x.

**Syntax:** `math.log2(x)`

**Example:**
```python
import math

print(math.log2(8))        # Output: 3.0
print(math.log2(16))       # Output: 4.0
print(math.log2(1024))     # Output: 10.0

# Find how many times to divide by 2
value = 64
divisions = math.log2(value)
print(f"64 / 2^{divisions} = 1")  # Output: 64 / 2^6.0 = 1
```

### math.log1p()
**Definition:** Returns the natural logarithm of 1+x (more accurate for small x).

**Syntax:** `math.log1p(x)`

**Example:**
```python
import math

print(math.log1p(0))       # Output: 0.0
print(math.log1p(0.01))    # Output: 0.00995033085316808
print(math.log1p(math.e - 1))  # Output: 1.0
```

### math.expm1()
**Definition:** Returns e^x - 1 (more accurate for small x).

**Syntax:** `math.expm1(x)`

**Example:**
```python
import math

print(math.expm1(0))       # Output: 0.0
print(math.expm1(1))       # Output: 1.718281828459045 (e - 1)
print(math.expm1(0.01))    # Output: 0.010050167084168056
```

---

## 4. Trigonometric Functions

### math.sin()
**Definition:** Returns the sine of x (x in radians).

**Syntax:** `math.sin(x)`

**Example:**
```python
import math

print(math.sin(0))                    # Output: 0.0
print(math.sin(math.pi / 2))          # Output: 1.0
print(math.sin(math.pi))              # Output: ~0.0
print(math.sin(math.radians(30)))     # Output: 0.5
```

### math.cos()
**Definition:** Returns the cosine of x (x in radians).

**Syntax:** `math.cos(x)`

**Example:**
```python
import math

print(math.cos(0))                    # Output: 1.0
print(math.cos(math.pi / 2))          # Output: ~0.0
print(math.cos(math.pi))              # Output: -1.0
print(math.cos(math.radians(60)))     # Output: 0.5
```

### math.tan()
**Definition:** Returns the tangent of x (x in radians).

**Syntax:** `math.tan(x)`

**Example:**
```python
import math

print(math.tan(0))                    # Output: 0.0
print(math.tan(math.pi / 4))          # Output: 1.0
print(math.tan(math.radians(45)))     # Output: 1.0

# tan(x) = sin(x) / cos(x)
x = math.pi / 3
print(math.tan(x))                    # Output: 1.7320508075688767
print(math.sin(x) / math.cos(x))      # Output: 1.7320508075688772
```

### math.asin()
**Definition:** Returns the arc sine of x (result in radians).

**Syntax:** `math.asin(x)`

**Example:**
```python
import math

print(math.asin(0))                   # Output: 0.0
print(math.asin(0.5))                 # Output: 0.5235987755982989
print(math.degrees(math.asin(0.5)))   # Output: 30.0
print(math.asin(1))                   # Output: 1.5707963267948966 (π/2)
```

### math.acos()
**Definition:** Returns the arc cosine of x (result in radians).

**Syntax:** `math.acos(x)`

**Example:**
```python
import math

print(math.acos(1))                   # Output: 0.0
print(math.acos(0.5))                 # Output: 1.0471975511965979
print(math.degrees(math.acos(0.5)))   # Output: 60.0
print(math.acos(0))                   # Output: 1.5707963267948966 (π/2)
```

### math.atan()
**Definition:** Returns the arc tangent of x (result in radians).

**Syntax:** `math.atan(x)`

**Example:**
```python
import math

print(math.atan(0))                   # Output: 0.0
print(math.atan(1))                   # Output: 0.7853981633974483 (π/4)
print(math.degrees(math.atan(1)))     # Output: 45.0
```

### math.atan2()
**Definition:** Returns atan(y/x) in radians, considering quadrant.

**Syntax:** `math.atan2(y, x)`

**Example:**
```python
import math

# Calculate angle from origin to point (x, y)
print(math.degrees(math.atan2(1, 1)))     # Output: 45.0
print(math.degrees(math.atan2(1, -1)))    # Output: 135.0
print(math.degrees(math.atan2(-1, -1)))   # Output: -135.0
print(math.degrees(math.atan2(-1, 1)))    # Output: -45.0

# Vector angle
x, y = 3, 4
angle = math.atan2(y, x)
print(f"Angle: {math.degrees(angle):.2f}°")  # Output: Angle: 53.13°
```

### math.hypot()
**Definition:** Returns the Euclidean distance √(x² + y²).

**Syntax:** `math.hypot(*coordinates)`

**Example:**
```python
import math

# 2D distance
print(math.hypot(3, 4))               # Output: 5.0

# 3D distance
print(math.hypot(1, 2, 2))            # Output: 3.0

# Distance between two points
x1, y1 = 0, 0
x2, y2 = 3, 4
distance = math.hypot(x2 - x1, y2 - y1)
print(f"Distance: {distance}")        # Output: Distance: 5.0
```

---

## 5. Hyperbolic Functions

### math.sinh()
**Definition:** Returns the hyperbolic sine of x.

**Syntax:** `math.sinh(x)`

**Example:**
```python
import math

print(math.sinh(0))      # Output: 0.0
print(math.sinh(1))      # Output: 1.1752011936438014
print(math.sinh(-1))     # Output: -1.1752011936438014
```

### math.cosh()
**Definition:** Returns the hyperbolic cosine of x.

**Syntax:** `math.cosh(x)`

**Example:**
```python
import math

print(math.cosh(0))      # Output: 1.0
print(math.cosh(1))      # Output: 1.5430806348152437
```

### math.tanh()
**Definition:** Returns the hyperbolic tangent of x.

**Syntax:** `math.tanh(x)`

**Example:**
```python
import math

print(math.tanh(0))      # Output: 0.0
print(math.tanh(1))      # Output: 0.7615941559557649
print(math.tanh(100))    # Output: 1.0 (approaches 1)
```

### math.asinh()
**Definition:** Returns the inverse hyperbolic sine of x.

**Syntax:** `math.asinh(x)`

**Example:**
```python
import math

print(math.asinh(0))     # Output: 0.0
print(math.asinh(1))     # Output: 0.881373587019543
```

### math.acosh()
**Definition:** Returns the inverse hyperbolic cosine of x.

**Syntax:** `math.acosh(x)`

**Example:**
```python
import math

print(math.acosh(1))     # Output: 0.0
print(math.acosh(2))     # Output: 1.3169578969248166
```

### math.atanh()
**Definition:** Returns the inverse hyperbolic tangent of x.

**Syntax:** `math.atanh(x)`

**Example:**
```python
import math

print(math.atanh(0))     # Output: 0.0
print(math.atanh(0.5))   # Output: 0.5493061443340548
```

---

## 6. Angular Conversion

### math.degrees()
**Definition:** Converts angle x from radians to degrees.

**Syntax:** `math.degrees(x)`

**Example:**
```python
import math

print(math.degrees(math.pi))          # Output: 180.0
print(math.degrees(math.pi / 2))      # Output: 90.0
print(math.degrees(math.pi / 4))      # Output: 45.0
print(math.degrees(2 * math.pi))      # Output: 360.0
```

### math.radians()
**Definition:** Converts angle x from degrees to radians.

**Syntax:** `math.radians(x)`

**Example:**
```python
import math

print(math.radians(180))              # Output: 3.141592653589793
print(math.radians(90))               # Output: 1.5707963267948966
print(math.radians(45))               # Output: 0.7853981633974483
print(math.radians(360))              # Output: 6.283185307179586
```

---

## 7. Special Functions

### math.gamma()
**Definition:** Returns the gamma function at x.

**Syntax:** `math.gamma(x)`

**Example:**
```python
import math

print(math.gamma(1))     # Output: 1.0
print(math.gamma(2))     # Output: 1.0
print(math.gamma(3))     # Output: 2.0
print(math.gamma(4))     # Output: 6.0
# Note: gamma(n) = (n-1)! for positive integers
```

### math.lgamma()
**Definition:** Returns the natural logarithm of the absolute value of the gamma function at x.

**Syntax:** `math.lgamma(x)`

**Example:**
```python
import math

print(math.lgamma(1))    # Output: 0.0
print(math.lgamma(5))    # Output: 3.178053830347946 (ln(24))
```

### math.erf()
**Definition:** Returns the error function at x.

**Syntax:** `math.erf(x)`

**Example:**
```python
import math

print(math.erf(0))       # Output: 0.0
print(math.erf(1))       # Output: 0.8427007929497149
print(math.erf(-1))      # Output: -0.8427007929497149
```

### math.erfc()
**Definition:** Returns the complementary error function at x (1 - erf(x)).

**Syntax:** `math.erfc(x)`

**Example:**
```python
import math

print(math.erfc(0))      # Output: 1.0
print(math.erfc(1))      # Output: 0.15729920705028513
```

---

## 8. Comparison & Testing

### math.isfinite()
**Definition:** Returns True if x is neither infinity nor NaN.

**Syntax:** `math.isfinite(x)`

**Example:**
```python
import math

print(math.isfinite(10))         # Output: True
print(math.isfinite(math.inf))   # Output: False
print(math.isfinite(math.nan))   # Output: False
```

### math.isinf()
**Definition:** Returns True if x is positive or negative infinity.

**Syntax:** `math.isinf(x)`

**Example:**
```python
import math

print(math.isinf(10))            # Output: False
print(math.isinf(math.inf))      # Output: True
print(math.isinf(-math.inf))     # Output: True
```

### math.isnan()
**Definition:** Returns True if x is NaN (Not a Number).

**Syntax:** `math.isnan(x)`

**Example:**
```python
import math

print(math.isnan(10))            # Output: False
print(math.isnan(math.nan))      # Output: True
print(math.isnan(float('nan')))  # Output: True
```

### math.isclose()
**Definition:** Returns True if values a and b are close to each other.

**Syntax:** `math.isclose(a, b, *, rel_tol=1e-09, abs_tol=0.0)`

**Example:**
```python
import math

print(math.isclose(1.0, 1.0))              # Output: True
print(math.isclose(1.0, 1.00000001))       # Output: True
print(math.isclose(1.0, 1.1))              # Output: False

# Floating point comparison
a = 0.1 + 0.1 + 0.1
b = 0.3
print(a == b)                              # Output: False
print(math.isclose(a, b))                  # Output: True
```

### math.copysign()
**Definition:** Returns a float with the magnitude of x and the sign of y.

**Syntax:** `math.copysign(x, y)`

**Example:**
```python
import math

print(math.copysign(5, -1))      # Output: -5.0
print(math.copysign(-5, 1))      # Output: 5.0
print(math.copysign(5, 1))       # Output: 5.0
```

### math.fmod()
**Definition:** Returns the remainder of x/y (as defined by the platform C library).

**Syntax:** `math.fmod(x, y)`

**Example:**
```python
import math

print(math.fmod(10, 3))          # Output: 1.0
print(math.fmod(-10, 3))         # Output: -1.0
print(math.fmod(10.5, 2))        # Output: 0.5
```

### math.remainder()
**Definition:** Returns the IEEE 754-style remainder of x with respect to y.

**Syntax:** `math.remainder(x, y)`

**Example:**
```python
import math

print(math.remainder(10, 3))     # Output: 1.0
print(math.remainder(10, 4))     # Output: 2.0
```

---

## 9. Practical Examples

### Example 1: Distance Calculator
```python
import math

def distance_2d(x1, y1, x2, y2):
    """Calculate distance between two 2D points"""
    return math.hypot(x2 - x1, y2 - y1)

def distance_3d(x1, y1, z1, x2, y2, z2):
    """Calculate distance between two 3D points"""
    return math.hypot(x2 - x1, y2 - y1, z2 - z1)

# Test
print(f"2D Distance: {distance_2d(0, 0, 3, 4)}")        # Output: 5.0
print(f"3D Distance: {distance_3d(0, 0, 0, 1, 2, 2)}")  # Output: 3.0
```

### Example 2: Circle Calculations
```python
import math

def circle_properties(radius):
    """Calculate circle properties"""
    circumference = 2 * math.pi * radius
    area = math.pi * radius ** 2
    return {
        'radius': radius,
        'circumference': circumference,
        'area': area,
        'diameter': 2 * radius
    }

circle = circle_properties(5)
print(f"Radius: {circle['radius']}")
print(f"Diameter: {circle['diameter']}")
print(f"Circumference: {circle['circumference']:.2f}")
print(f"Area: {circle['area']:.2f}")
# Output:
# Radius: 5
# Diameter: 10
# Circumference: 31.42
# Area: 78.54
```

### Example 3: Angle Between Vectors
```python
import math

def angle_between_vectors(x1, y1, x2, y2):
    """Calculate angle between two vectors in degrees"""
    # Calculate dot product
    dot_product = x1 * x2 + y1 * y2
    
    # Calculate magnitudes
    mag1 = math.hypot(x1, y1)
    mag2 = math.hypot(x2, y2)
    
    # Calculate angle
    cos_angle = dot_product / (mag1 * mag2)
    angle_rad = math.acos(cos_angle)
    angle_deg = math.degrees(angle_rad)
    
    return angle_deg

angle = angle_between_vectors(1, 0, 0, 1)
print(f"Angle: {angle}°")  # Output: Angle: 90.0°
```

### Example 4: Compound Interest Calculator
```python
import math

def compound_interest(principal, rate, time, n=1):
    """
    Calculate compound interest
    principal: Initial amount
    rate: Annual interest rate (as decimal)
    time: Time in years
    n: Number of times interest is compounded per year
    """
    if n == float('inf'):  # Continuous compounding
        amount = principal * math.exp(rate * time)
    else:
        amount = principal * math.pow(1 + rate/n, n*time)
    
    interest = amount - principal
    return amount, interest

# Quarterly compounding
amount, interest = compound_interest(1000, 0.05, 10, 4)
print(f"Amount: ${amount:.2f}, Interest: ${interest:.2f}")
# Output: Amount: $1643.62, Interest: $643.62

# Continuous compounding
amount, interest = compound_interest(1000, 0.05, 10, float('inf'))
print(f"Amount: ${amount:.2f}, Interest: ${interest:.2f}")
# Output: Amount: $1648.72, Interest: $648.72
```

### Example 5: Prime Number Check
```python
import math

def is_prime(n):
    """Check if a number is prime"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check odd divisors up to sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

# Test
for num in [2, 17, 20, 29, 100]:
    print(f"{num} is prime: {is_prime(num)}")
# Output:
# 2 is prime: True
# 17 is prime: True
# 20 is prime: False
# 29 is prime: True
# 100 is prime: False
```

### Example 6: Quadratic Equation Solver
```python
import math

def solve_quadratic(a, b, c):
    """Solve quadratic equation ax² + bx + c = 0"""
    discriminant = b**2 - 4*a*c
    
    if discriminant < 0:
        return "No real solutions"
    elif discriminant == 0:
        x = -b / (2*a)
        return f"One solution: x = {x}"
    else:
        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)
        return f"Two solutions: x1 = {x1}, x2 = {x2}"

print(solve_quadratic(1, -5, 6))
# Output: Two solutions: x1 = 3.0, x2 = 2.0
```

---

## Summary Table

| Function | Purpose | Example |
|----------|---------|---------|
| `math.sqrt(x)` | Square root | `math.sqrt(16)` → `4.0` |
| `math.pow(x, y)` | x to the power y | `math.pow(2, 3)` → `8.0` |
| `math.ceil(x)` | Round up | `math.ceil(4.2)` → `5` |
| `math.floor(x)` | Round down | `math.floor(4.8)` → `4` |
| `math.factorial(x)` | x! | `math.factorial(5)` → `120` |
| `math.gcd(a, b)` | Greatest common divisor | `math.gcd(48, 18)` → `6` |
| `math.sin(x)` | Sine (radians) | `math.sin(math.pi/2)` → `1.0` |
| `math.cos(x)` | Cosine (radians) | `math.cos(0)` → `1.0` |
| `math.tan(x)` | Tangent (radians) | `math.tan(math.pi/4)` → `1.0` |
| `math.degrees(x)` | Radians to degrees | `math.degrees(math.pi)` → `180.0` |
| `math.radians(x)` | Degrees to radians | `math.radians(180)` → `3.14...` |
| `math.log(x)` | Natural logarithm | `math.log(math.e)` → `1.0` |
| `math.log10(x)` | Base-10 logarithm | `math.log10(100)` → `2.0` |
| `math.exp(x)` | e to the power x | `math.exp(1)` → `2.718...` |
| `math.hypot(x, y)` | Euclidean distance | `math.hypot(3, 4)` → `5.0` |

---

## Constants Quick Reference

| Constant | Value | Description |
|----------|-------|-------------|
| `math.pi` | 3.14159... | Ratio of circumference to diameter |
| `math.e` | 2.71828... | Base of natural logarithm |
| `math.tau` | 6.28318... | 2π (one full turn) |
| `math.inf` | ∞ | Positive infinity |
| `math.nan` | NaN | Not a Number |
