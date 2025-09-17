# For Loop Exercises

This directory contains exercises to help you practice Python's for loops. For loops are essential for iterating over sequences and processing collections of data.

## Setup
1. Open your terminal/command prompt
2. Navigate to this directory
3. Run the exercises: `python for_loops.py`
4. Or work interactively: `python3 -i for_loops.py`

## Key Concepts

### Basic For Loop
```python
for item in sequence:
    # process each item
```

### Range Function
```python
for i in range(5):        # 0, 1, 2, 3, 4
for i in range(1, 6):     # 1, 2, 3, 4, 5
for i in range(0, 10, 2): # 0, 2, 4, 6, 8
```

### Enumerate for Index and Value
```python
for index, value in enumerate(items):
    print(f"{index}: {value}")
```

### Zip for Multiple Sequences
```python
for a, b in zip(list1, list2):
    print(f"{a} - {b}")
```

## List Comprehensions
Concise way to create lists:
```python
squares = [x**2 for x in range(5)]        # [0, 1, 4, 9, 16]
evens = [x for x in numbers if x % 2 == 0] # filter even numbers
```

## Dictionary Iteration
```python
for key in dict:           # iterate over keys
for value in dict.values(): # iterate over values  
for key, value in dict.items(): # iterate over key-value pairs
```

## Advanced Patterns
- **Nested loops**: Loop inside another loop
- **Break**: Exit the loop early
- **Continue**: Skip to next iteration
- **Else clause**: Runs if loop completes without break

## Tips
- Use `enumerate()` when you need both index and value
- Use `zip()` to iterate over multiple sequences together
- List comprehensions are more Pythonic than explicit for loops for simple transformations
- Consider using built-in functions like `sum()`, `max()`, `min()` instead of manual loops
- Use `range(len(sequence))` only when you specifically need indices