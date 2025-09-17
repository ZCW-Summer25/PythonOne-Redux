# If/Elif/Else Exercises

This directory contains exercises to help you practice Python's conditional statements. The if/elif/else structure is fundamental for making decisions in your programs.

## Setup
1. Open your terminal/command prompt
2. Navigate to this directory
3. Run the exercises: `python conditionals.py`
4. Or work interactively: `python3 -i conditionals.py`

## Key Concepts

### Basic If Statement
```python
if condition:
    # code to execute if condition is True
```

### If/Else Statement
```python
if condition:
    # code if True
else:
    # code if False
```

### If/Elif/Else Chain
```python
if condition1:
    # code if condition1 is True
elif condition2:
    # code if condition2 is True
else:
    # code if all conditions are False
```

## Python Truthiness
- **Falsy values**: False, None, 0, 0.0, "", [], {}, set()
- **Truthy values**: Everything else (True, non-zero numbers, non-empty strings/lists/dicts)

## Comparison Operators
- `==` equality
- `!=` inequality  
- `<` less than
- `<=` less than or equal
- `>` greater than
- `>=` greater than or equal

## Logical Operators
- `and` - both conditions must be True
- `or` - at least one condition must be True
- `not` - reverses the truth value

## Tips
- Use parentheses for complex conditions: `if (a > 5) and (b < 10):`
- Multiple conditions can be chained: `if 0 <= score <= 100:`
- Use `elif` instead of multiple separate `if` statements for mutually exclusive conditions
- Consider using the ternary operator for simple cases: `result = "pass" if score >= 60 else "fail"`