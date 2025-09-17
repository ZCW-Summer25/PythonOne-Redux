# Python Integers: Complete Guide

Python integers are one of the most fundamental data types you'll work with. Unlike many other programming languages, Python provides a unified integer type that handles both small and arbitrarily large numbers seamlessly.

## The Unified int Type

In Python 3, there's only one integer type: `int`. This represents a significant simplification from Python 2, which had separate `int` and `long` types.

```python
# All of these are int type
small_number = 42
large_number = 999999999999999999999999999999
negative_number = -15
zero = 0

print(type(small_number))  # <class 'int'>
print(type(large_number))  # <class 'int'>
```

## Arbitrary Precision

Python integers have **arbitrary precision**, meaning they can be as large as your computer's memory allows:

```python
# This would overflow in many languages, but Python handles it fine
huge_number = 2 ** 1000
print(len(str(huge_number)))  # Shows how many digits this has!

# Factorial of large numbers work perfectly
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(100))  # No overflow!
```

## Integer Operations

### Basic Arithmetic
```python
a, b = 10, 3

print(a + b)    # 13 (addition)
print(a - b)    # 7  (subtraction)
print(a * b)    # 30 (multiplication)
print(a ** b)   # 1000 (exponentiation - 10^3)
```

### Division Operations
Python has two division operators:

```python
a, b = 10, 3

print(a / b)    # 3.3333... (true division, returns float)
print(a // b)   # 3 (floor division, returns int)
print(a % b)    # 1 (modulo/remainder)

# divmod() returns both quotient and remainder
quotient, remainder = divmod(a, b)
print(quotient, remainder)  # 3, 1
```

### Comparison Operations
```python
a, b = 5, 10

print(a == b)   # False (equality)
print(a != b)   # True (inequality)
print(a < b)    # True (less than)
print(a <= b)   # True (less than or equal)
print(a > b)    # False (greater than)
print(a >= b)   # False (greater than or equal)
```

## Type Conversion

### From Strings
```python
# Basic conversion
number = int("42")
print(number)  # 42

# Different bases
binary_num = int("1010", 2)      # Binary (base 2)
octal_num = int("17", 8)         # Octal (base 8)
hex_num = int("ff", 16)          # Hexadecimal (base 16)

print(binary_num, octal_num, hex_num)  # 10, 15, 255

# Safe conversion with error handling
def safe_int(value):
    try:
        return int(value)
    except ValueError:
        return None

print(safe_int("123"))   # 123
print(safe_int("abc"))   # None
```

### To Strings
```python
number = 42

# Basic conversion
str_num = str(number)
print(str_num)  # "42"

# Different bases
binary_str = bin(number)    # "0b101010"
octal_str = oct(number)     # "0o52"
hex_str = hex(number)       # "0x2a"

# Clean binary/hex (without prefix)
clean_binary = bin(number)[2:]  # "101010"
clean_hex = hex(number)[2:]     # "2a"
```

### From Floats
```python
# Truncates decimal part (doesn't round!)
print(int(3.7))   # 3
print(int(3.9))   # 3
print(int(-3.7))  # -3

# For rounding, use round() first
print(int(round(3.7)))  # 4
```

## Boolean Context

In boolean contexts, integers follow these rules:
- `0` is falsy
- All other integers (positive or negative) are truthy

```python
if 5:
    print("5 is truthy")  # This prints

if 0:
    print("0 is truthy")  # This doesn't print
else:
    print("0 is falsy")   # This prints

# Useful in while loops
countdown = 3
while countdown:
    print(f"T-minus {countdown}")
    countdown -= 1
print("Blast off!")
```

## Bitwise Operations

Python supports bitwise operations for binary manipulation:

```python
a, b = 12, 7  # 12 = 1100, 7 = 0111 in binary

print(a & b)    # 4 (bitwise AND: 0100)
print(a | b)    # 15 (bitwise OR: 1111)
print(a ^ b)    # 11 (bitwise XOR: 1011)
print(~a)       # -13 (bitwise NOT)
print(a << 2)   # 48 (left shift: 110000)
print(a >> 2)   # 3 (right shift: 11)
```

## Built-in Functions

Python provides many useful built-in functions for integers:

```python
numbers = [1, 5, 3, 9, 2]

print(abs(-42))           # 42 (absolute value)
print(min(numbers))       # 1 (minimum)
print(max(numbers))       # 9 (maximum)
print(sum(numbers))       # 20 (sum)
print(len(str(12345)))    # 5 (digit count via string length)

# divmod for quotient and remainder
print(divmod(17, 5))      # (3, 2)

# pow with three arguments does modular exponentiation
print(pow(2, 10, 1000))   # 24 (2^10 % 1000)
```

## Common Patterns and Idioms

### Checking if Even/Odd
```python
def is_even(n):
    return n % 2 == 0

def is_odd(n):
    return n % 2 == 1  # or != 0
```

### Swapping Variables
```python
# Pythonic way - no temporary variable needed
a, b = 10, 20
a, b = b, a
print(a, b)  # 20, 10
```

### Range Generation
```python
# range() is fundamental for integer sequences
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(2, 8):     # 2, 3, 4, 5, 6, 7
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print(i)
```

### List Comprehensions with Integers
```python
# Squares of numbers 1-10
squares = [x**2 for x in range(1, 11)]

# Even numbers from 1-20
evens = [x for x in range(1, 21) if x % 2 == 0]

# Sum of digits in a number
def sum_digits(n):
    return sum(int(digit) for digit in str(n))
```

## Performance Considerations

- Integer operations are generally very fast
- Very large integers (thousands of digits) can slow down operations
- Use `//` instead of `int(a/b)` for integer division
- Bitwise operations are extremely fast for powers of 2

## Common Pitfalls

1. **Division always returns float in Python 3**:
   ```python
   print(type(10 / 2))   # <class 'float'>, not int!
   print(type(10 // 2))  # <class 'int'>
   ```

2. **int() truncates, doesn't round**:
   ```python
   print(int(3.9))  # 3, not 4!
   ```

3. **Leading zeros in string conversion**:
   ```python
   # This is octal in some contexts, but int() treats it as decimal
   print(int("010"))  # 10, not 8
   ```

Understanding these integer fundamentals will serve you well throughout your Python programming journey. Integers are used everywhere - as loop counters, array indices, mathematical calculations, and much more.