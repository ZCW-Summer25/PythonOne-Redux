# Python If/Elif/Else Statements: Complete Guide

Python's if/elif/else statements form the backbone of decision-making in programming. These conditional statements allow your programs to execute different code paths based on specific conditions, making your code intelligent and responsive to different scenarios.

## What Are Conditional Statements?

Conditional statements are control flow constructs that execute different blocks of code based on whether certain conditions are true or false. They're essential for creating programs that can make decisions, validate input, handle different scenarios, and respond dynamically to data.

```python
# Simple decision-making
age = 18
if age >= 18:
    print("You can vote!")
else:
    print("You cannot vote yet.")
```

## Basic Syntax and Structure

### Simple If Statement
```python
if condition:
    # Code executed if condition is True
    pass
```

### If/Else Statement
```python
if condition:
    # Code executed if condition is True
    pass
else:
    # Code executed if condition is False
    pass
```

### If/Elif/Else Chain
```python
if condition1:
    # Code executed if condition1 is True
    pass
elif condition2:
    # Code executed if condition2 is True
    pass
elif condition3:
    # Code executed if condition3 is True
    pass
else:
    # Code executed if all conditions are False
    pass
```

## How Control Flow Works

Python evaluates conditions from top to bottom and executes the first block where the condition is True. Once a condition is met, Python skips all remaining elif and else blocks.

```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:    # This condition is True
    grade = "B"      # This code executes
elif score >= 70:    # This is skipped (even though it's also True)
    grade = "C"      # This is skipped
else:                # This is skipped
    grade = "F"      # This is skipped

print(grade)  # Prints "B"
```

## The Importance of Control Flow

Control flow and decision-making are fundamental to programming because they enable:

1. **Input Validation**: Ensuring data meets requirements before processing
2. **Error Handling**: Responding appropriately to unexpected situations
3. **Business Logic**: Implementing rules and policies in software
4. **User Experience**: Creating responsive interfaces that adapt to user choices
5. **Algorithm Implementation**: Making decisions in sorting, searching, and optimization

```python
# Input validation example
def divide_numbers(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    else:
        return a / b

# Business logic example
def calculate_discount(total, customer_type):
    if customer_type == "premium":
        return total * 0.20
    elif customer_type == "regular":
        return total * 0.10
    else:
        return 0.0
```

## Truthiness in Python

Python's concept of "truthiness" determines what values are considered True or False in boolean contexts. Understanding this is crucial for writing effective conditional statements.

### Falsy Values
These values are considered False in boolean contexts:
- `False` (the boolean False)
- `None` (the null value)
- `0` (zero in any numeric type)
- `""` (empty string)
- `[]` (empty list)
- `{}` (empty dictionary)
- `set()` (empty set)

### Truthy Values
Everything else is considered True:
- `True` (the boolean True)
- Any non-zero number
- Any non-empty string
- Any non-empty collection

```python
# Truthiness examples
if [1, 2, 3]:  # Non-empty list is truthy
    print("List has items")

if "":  # Empty string is falsy
    print("This won't print")

if 0:  # Zero is falsy
    print("This won't print")

# Practical truthiness
def process_data(data):
    if data:  # Check if data exists and is not empty
        for item in data:
            print(item)
    else:
        print("No data to process")
```

## Comparison Operators

Python provides rich comparison operators for building conditions:

```python
a, b = 10, 5

# Equality and inequality
print(a == b)   # False (equal to)
print(a != b)   # True (not equal to)

# Numerical comparisons
print(a > b)    # True (greater than)
print(a < b)    # False (less than)
print(a >= b)   # True (greater than or equal)
print(a <= b)   # False (less than or equal)

# Chained comparisons (Pythonic!)
age = 25
if 18 <= age <= 65:
    print("Working age")

# Identity and membership
items = [1, 2, 3]
if 2 in items:
    print("Found!")

if items is not None:
    print("Items exist")
```

## Logical Operators

Combine multiple conditions using logical operators:

```python
# AND - both conditions must be True
age = 25
has_license = True
if age >= 18 and has_license:
    print("Can drive")

# OR - at least one condition must be True
is_weekend = True
is_holiday = False
if is_weekend or is_holiday:
    print("No work today!")

# NOT - reverses the truth value
is_raining = False
if not is_raining:
    print("Great day for a picnic!")

# Complex combinations with parentheses
temperature = 75
is_sunny = True
has_time = True
if (temperature > 70 and is_sunny) and has_time:
    print("Perfect for outdoor activities!")
```

## Best Practices and Pythonic Idioms

### 1. Use elif Instead of Multiple ifs
```python
# Good - mutually exclusive conditions
grade = 85
if grade >= 90:
    letter = "A"
elif grade >= 80:
    letter = "B"
elif grade >= 70:
    letter = "C"
else:
    letter = "F"

# Avoid - inefficient and potentially wrong
if grade >= 90:
    letter = "A"
if grade >= 80:  # This could overwrite the "A"!
    letter = "B"
```

### 2. Leverage Truthiness
```python
# Pythonic - direct truthiness check
def process_items(items):
    if items:  # Checks for both existence and non-emptiness
        return len(items)
    return 0

# Less Pythonic
def process_items_verbose(items):
    if items is not None and len(items) > 0:
        return len(items)
    return 0
```

### 3. Use Ternary Operator for Simple Cases
```python
# Concise conditional assignment
status = "adult" if age >= 18 else "minor"

# Instead of
if age >= 18:
    status = "adult"
else:
    status = "minor"
```

### 4. Early Return Pattern
```python
# Clean function structure
def calculate_discount(amount, customer_type):
    if amount <= 0:
        return 0
    
    if customer_type == "premium":
        return amount * 0.20
    elif customer_type == "gold":
        return amount * 0.15
    elif customer_type == "silver":
        return amount * 0.10
    
    return 0  # No discount for regular customers
```

### 5. Avoid Deep Nesting
```python
# Good - flat structure
def process_user(user):
    if not user:
        return "No user provided"
    
    if not user.get("active"):
        return "User inactive"
    
    if not user.get("permissions"):
        return "No permissions"
    
    return "Processing user..."

# Avoid - deep nesting
def process_user_nested(user):
    if user:
        if user.get("active"):
            if user.get("permissions"):
                return "Processing user..."
            else:
                return "No permissions"
        else:
            return "User inactive"
    else:
        return "No user provided"
```

## Interaction with Other Python Features

### With Boolean Logic
```python
# Combining with boolean variables and functions
def is_valid_email(email):
    return "@" in email and "." in email

def can_register(email, age, agrees_terms):
    return (is_valid_email(email) and 
            age >= 13 and 
            agrees_terms)

if can_register(user_email, user_age, user_agrees):
    print("Registration successful!")
```

### With Lists and Iteration
```python
# Filtering with conditionals
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# List comprehension with conditional
evens = [n for n in numbers if n % 2 == 0]

# Conditional logic in loops
for number in numbers:
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")
```

### With Functions and Return Values
```python
# Functions returning different types based on conditions
def safe_divide(a, b):
    if b == 0:
        return None  # Return None for error case
    else:
        return a / b  # Return float for success case

result = safe_divide(10, 2)
if result is not None:
    print(f"Result: {result}")
else:
    print("Division by zero error")
```

### With Exception Handling
```python
# Combining conditionals with try/except
def convert_to_int(value):
    if not value:  # Check for empty/None values first
        return 0
    
    try:
        return int(value)
    except ValueError:
        if value.lower() in ["true", "yes", "on"]:
            return 1
        elif value.lower() in ["false", "no", "off"]:
            return 0
        else:
            return None
```

## Advanced Patterns

### Match Statement (Python 3.10+)
For complex conditional logic, consider the match statement:

```python
# Modern pattern matching
def handle_response(status_code):
    match status_code:
        case 200:
            return "Success"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case code if 400 <= code < 500:
            return "Client Error"
        case _:
            return "Unknown Status"
```

### Dictionary-Based Dispatch
```python
# Alternative to long if/elif chains
def get_grade_letter(score):
    grade_ranges = {
        (90, 100): "A",
        (80, 89): "B",
        (70, 79): "C",
        (60, 69): "D",
    }
    
    for (min_score, max_score), letter in grade_ranges.items():
        if min_score <= score <= max_score:
            return letter
    return "F"
```

## Performance Considerations

- **Order matters**: Place most likely conditions first in if/elif chains
- **Short-circuit evaluation**: Use `and`/`or` operators efficiently
- **Avoid repeated function calls**: Store results in variables

```python
# Efficient - most common case first
def categorize_temperature(temp):
    if 60 <= temp <= 80:  # Most common range
        return "comfortable"
    elif temp > 80:
        return "hot"
    else:
        return "cold"

# Efficient - avoid repeated expensive calls
def process_data(data_source):
    data = fetch_data(data_source)  # Store result
    if data and len(data) > 100:   # Use stored result
        return "large dataset"
    elif data:
        return "small dataset"
    else:
        return "no data"
```

## Common Pitfalls

### 1. Assignment vs. Comparison
```python
# Wrong - assignment instead of comparison
x = 5
if x = 5:  # SyntaxError!
    print("x is 5")

# Correct
if x == 5:
    print("x is 5")
```

### 2. Floating Point Comparisons
```python
# Problematic - floating point precision issues
if 0.1 + 0.2 == 0.3:  # This is False!
    print("Math works")

# Better - use tolerance for floating point comparisons
if abs((0.1 + 0.2) - 0.3) < 1e-10:
    print("Math works")
```

### 3. Mutable Default Arguments in Conditions
```python
# Dangerous - mutable default argument
def add_item(item, items=[]):
    if not items:  # This check becomes problematic
        items = []  # This line never executes after first call
    items.append(item)
    return items

# Safe - use None as default
def add_item_safe(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

## Summary Table

| Statement | Purpose | When to Use |
|-----------|---------|-------------|
| `if` | Execute code when condition is True | Single condition check |
| `if/else` | Choose between two alternatives | Binary decision |
| `if/elif/else` | Choose from multiple alternatives | Multiple mutually exclusive conditions |
| `and` | Both conditions must be True | Compound requirements |
| `or` | At least one condition must be True | Alternative conditions |
| `not` | Reverse truth value | Negation logic |
| Ternary `x if condition else y` | Conditional assignment | Simple value selection |

## Related Topics in This Repository

Understanding if/elif/else statements connects to several other fundamental Python concepts covered in this repository:

- **[Boolean Logic](../bool-and-boolean/)**: Essential for understanding condition evaluation and truthiness
- **[Comparison Operators](../bool-and-boolean/)**: Used to create conditions for if statements
- **[While Loops](../while-loops/)**: Often use conditional logic to determine when to continue looping
- **[For Loops](../for-loops/)**: Can contain conditional logic to process items selectively
- **[Lists](../lists/)**: Frequently used with conditionals for filtering, searching, and processing data
- **[Strings](../strings/)**: String methods and comparisons often appear in conditional statements
- **[Integer Operations](../int-and-integer/)**: Numerical comparisons are common in conditional logic

Mastering conditional statements gives you the power to create intelligent, responsive Python programs that can handle real-world complexity and make decisions based on data, user input, and changing conditions.