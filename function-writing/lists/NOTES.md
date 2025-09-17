# Python Lists: Complete Guide

Lists are Python's most versatile and commonly used data structure. They're ordered, mutable collections that can hold any type of object. Understanding lists deeply is essential for effective Python programming, as they appear in almost every Python program.

## Understanding Lists

Lists are **ordered collections** that can store multiple items. They're **mutable**, meaning you can change their contents after creation:

```python
# Creating lists
empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed_types = [1, "hello", 3.14, True, [1, 2, 3]]
from_range = list(range(5))  # [0, 1, 2, 3, 4]

# Lists are ordered and indexed
fruits = ['apple', 'banana', 'cherry']
print(fruits[0])   # 'apple' (first item)
print(fruits[-1])  # 'cherry' (last item)
print(len(fruits)) # 3 (number of items)
```

## List Creation Methods

```python
# Empty list
empty = []
also_empty = list()

# From iterables
string_chars = list("hello")        # ['h', 'e', 'l', 'l', 'o']
range_list = list(range(1, 6))      # [1, 2, 3, 4, 5]
tuple_to_list = list((1, 2, 3))     # [1, 2, 3]

# List multiplication
zeros = [0] * 5                     # [0, 0, 0, 0, 0]
pattern = ['a', 'b'] * 3            # ['a', 'b', 'a', 'b', 'a', 'b']

# List comprehensions (covered in detail later)
squares = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]
```

## Accessing List Elements

### Indexing
```python
fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']

# Positive indexing (0-based)
print(fruits[0])   # 'apple'
print(fruits[2])   # 'cherry'

# Negative indexing (from the end)
print(fruits[-1])  # 'elderberry' (last item)
print(fruits[-2])  # 'date' (second to last)

# Index out of range raises IndexError
# print(fruits[10])  # IndexError!
```

### Slicing
```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Basic slicing [start:stop]
print(numbers[2:5])    # [2, 3, 4] (stop is exclusive)
print(numbers[:3])     # [0, 1, 2] (from beginning)
print(numbers[7:])     # [7, 8, 9] (to end)
print(numbers[:])      # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] (entire list)

# Step slicing [start:stop:step]
print(numbers[::2])    # [0, 2, 4, 6, 8] (every 2nd element)
print(numbers[1::2])   # [1, 3, 5, 7, 9] (every 2nd, starting at 1)
print(numbers[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (reversed)

# Negative indices in slicing
print(numbers[-3:-1])  # [7, 8] (last 3 to last 1, exclusive)
```

## Modifying Lists

### Adding Elements
```python
fruits = ['apple', 'banana']

# append(): Add single item to end
fruits.append('cherry')
print(fruits)  # ['apple', 'banana', 'cherry']

# insert(): Add item at specific position
fruits.insert(1, 'blueberry')
print(fruits)  # ['apple', 'blueberry', 'banana', 'cherry']

# extend(): Add multiple items to end
fruits.extend(['date', 'elderberry'])
print(fruits)  # ['apple', 'blueberry', 'banana', 'cherry', 'date', 'elderberry']

# Using + operator (creates new list)
more_fruits = fruits + ['fig', 'grape']
print(more_fruits)

# Using += operator (modifies existing list)
fruits += ['fig', 'grape']
print(fruits)
```

### Removing Elements
```python
numbers = [1, 2, 3, 2, 4, 2, 5]

# remove(): Remove first occurrence of value
numbers.remove(2)
print(numbers)  # [1, 3, 2, 4, 2, 5]

# pop(): Remove and return item at index (default: last item)
last_item = numbers.pop()
print(last_item)  # 5
print(numbers)    # [1, 3, 2, 4, 2]

specific_item = numbers.pop(1)
print(specific_item)  # 3
print(numbers)        # [1, 2, 4, 2]

# del statement: Remove by index or slice
del numbers[0]
print(numbers)  # [2, 4, 2]

# clear(): Remove all items
numbers.clear()
print(numbers)  # []
```

### Modifying Elements
```python
colors = ['red', 'green', 'blue']

# Modify single element
colors[1] = 'yellow'
print(colors)  # ['red', 'yellow', 'blue']

# Modify slice
colors[1:3] = ['orange', 'purple', 'pink']
print(colors)  # ['red', 'orange', 'purple', 'pink']

# Replace with different number of elements
letters = ['a', 'b', 'c', 'd', 'e']
letters[1:4] = ['X', 'Y']
print(letters)  # ['a', 'X', 'Y', 'e']
```

## List Methods

### Information Methods
```python
numbers = [1, 2, 3, 2, 4, 2, 5]

# count(): Count occurrences of value
print(numbers.count(2))  # 3

# index(): Find first occurrence of value
print(numbers.index(2))  # 1
print(numbers.index(2, 2))  # 3 (start search from index 2)

# len(): Get list length (built-in function)
print(len(numbers))  # 7
```

### Sorting and Reversing
```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sort(): Sort in place
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

numbers.sort(reverse=True)
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]

# sorted(): Return new sorted list (built-in function)
original = [3, 1, 4, 1, 5]
sorted_list = sorted(original)
print(original)     # [3, 1, 4, 1, 5] (unchanged)
print(sorted_list)  # [1, 1, 3, 4, 5]

# reverse(): Reverse in place
letters = ['a', 'b', 'c', 'd']
letters.reverse()
print(letters)  # ['d', 'c', 'b', 'a']

# reversed(): Return new reversed iterator (built-in function)
original = [1, 2, 3, 4]
reversed_list = list(reversed(original))
print(reversed_list)  # [4, 3, 2, 1]
```

### Custom Sorting
```python
# Sort by string length
words = ['python', 'java', 'c', 'javascript']
words.sort(key=len)
print(words)  # ['c', 'java', 'python', 'javascript']

# Sort by custom function
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
students.sort(key=lambda student: student[1])  # Sort by grade
print(students)  # [('Charlie', 78), ('Alice', 85), ('Bob', 90)]

# Multiple criteria sorting
data = [('Alice', 25, 85), ('Bob', 30, 90), ('Charlie', 25, 78)]
# Sort by age, then by score
data.sort(key=lambda x: (x[1], x[2]))
print(data)  # [('Charlie', 25, 78), ('Alice', 25, 85), ('Bob', 30, 90)]
```

## List Comprehensions

List comprehensions provide a concise way to create lists based on existing iterables:

### Basic Syntax
```python
# Basic pattern: [expression for item in iterable]
squares = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Transform strings
words = ['hello', 'world', 'python']
uppercase = [word.upper() for word in words]
print(uppercase)  # ['HELLO', 'WORLD', 'PYTHON']

# Extract parts of data
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
names = [name for name, grade in students]
print(names)  # ['Alice', 'Bob', 'Charlie']
```

### With Conditions
```python
# Filter with condition: [expression for item in iterable if condition]
numbers = range(20)
evens = [x for x in numbers if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Transform and filter
words = ['hello', 'world', 'python', 'programming']
long_words = [word.upper() for word in words if len(word) > 5]
print(long_words)  # ['PYTHON', 'PROGRAMMING']

# Conditional expression
numbers = range(10)
labels = ['even' if x % 2 == 0 else 'odd' for x in numbers]
print(labels)  # ['even', 'odd', 'even', 'odd', ...]
```

### Nested List Comprehensions
```python
# Flatten a 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(flattened)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Create multiplication table
multiplication_table = [[i * j for j in range(1, 6)] for i in range(1, 6)]
for row in multiplication_table:
    print(row)
# [1, 2, 3, 4, 5]
# [2, 4, 6, 8, 10]
# [3, 6, 9, 12, 15]
# [4, 8, 12, 16, 20]
# [5, 10, 15, 20, 25]
```

## Lists and Mutability

Understanding mutability is crucial for working with lists correctly:

### Mutable Objects
```python
# Lists are mutable - they can be changed
original = [1, 2, 3]
original.append(4)
print(original)  # [1, 2, 3, 4] - original list changed

# Assignment creates references, not copies
list1 = [1, 2, 3]
list2 = list1  # list2 refers to the same object as list1
list2.append(4)
print(list1)  # [1, 2, 3, 4] - list1 changed too!
print(list2)  # [1, 2, 3, 4]
print(list1 is list2)  # True - same object
```

### Copying Lists
```python
original = [1, 2, 3, [4, 5]]

# Shallow copy methods
copy1 = original[:]           # Slice copy
copy2 = original.copy()       # copy() method
copy3 = list(original)        # list() constructor
import copy
copy4 = copy.copy(original)   # copy.copy()

# These are independent lists
copy1.append(6)
print(original)  # [1, 2, 3, [4, 5]] - unchanged
print(copy1)     # [1, 2, 3, [4, 5], 6]

# But shallow copies share nested objects
copy1[3].append(7)
print(original)  # [1, 2, 3, [4, 5, 7]] - nested list changed!
print(copy1)     # [1, 2, 3, [4, 5, 7], 6]

# Deep copy for complete independence
deep_copy = copy.deepcopy(original)
deep_copy[3].append(8)
print(original)   # [1, 2, 3, [4, 5, 7]] - unchanged
print(deep_copy)  # [1, 2, 3, [4, 5, 7, 8], 6]
```

### Lists as Function Parameters
```python
def modify_list(lst):
    lst.append(99)
    lst[0] = 'changed'

def create_new_list(lst):
    return lst + [99]  # Creates new list

# Original list is modified
original = [1, 2, 3]
modify_list(original)
print(original)  # ['changed', 2, 3, 99]

# Original list is unchanged
original = [1, 2, 3]
new_list = create_new_list(original)
print(original)  # [1, 2, 3] - unchanged
print(new_list)  # [1, 2, 3, 99]
```

## Common List Patterns

### Filtering
```python
# Filter positive numbers
numbers = [-2, -1, 0, 1, 2, 3]
positives = [x for x in numbers if x > 0]
print(positives)  # [1, 2, 3]

# Using filter() function
positives_alt = list(filter(lambda x: x > 0, numbers))
print(positives_alt)  # [1, 2, 3]
```

### Mapping/Transformation
```python
# Square all numbers
numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares)  # [1, 4, 9, 16, 25]

# Using map() function
squares_alt = list(map(lambda x: x**2, numbers))
print(squares_alt)  # [1, 4, 9, 16, 25]
```

### Aggregation
```python
numbers = [1, 2, 3, 4, 5]

# Sum, min, max
total = sum(numbers)        # 15
minimum = min(numbers)      # 1
maximum = max(numbers)      # 5

# All/any
all_positive = all(x > 0 for x in numbers)    # True
any_negative = any(x < 0 for x in numbers)    # False

# Custom aggregation
product = 1
for num in numbers:
    product *= num
print(product)  # 120
```

### Grouping and Counting
```python
# Count items
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'banana']
from collections import Counter
word_counts = Counter(words)
print(word_counts)  # Counter({'banana': 3, 'apple': 2, 'cherry': 1})

# Group by criteria
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
odds = [x for x in numbers if x % 2 == 1]
print(f"Evens: {evens}")  # Evens: [2, 4, 6, 8, 10]
print(f"Odds: {odds}")    # Odds: [1, 3, 5, 7, 9]
```

## Performance Considerations

### Efficient Operations
```python
# Fast operations (O(1) - constant time)
my_list = [1, 2, 3, 4, 5]
my_list.append(6)        # Add to end
last_item = my_list.pop() # Remove from end
length = len(my_list)     # Get length

# Slower operations (O(n) - linear time)
my_list.insert(0, 0)     # Insert at beginning
my_list.remove(3)        # Remove by value
my_list.pop(0)           # Remove from beginning
```

### Memory Efficiency
```python
# List comprehensions are often faster than loops
# Fast
squares = [x**2 for x in range(1000)]

# Slower
squares = []
for x in range(1000):
    squares.append(x**2)

# For large datasets, consider generators
# Memory efficient for one-time iteration
squares_gen = (x**2 for x in range(1000000))
```

## Common Pitfalls

1. **Modifying list while iterating**:
   ```python
   # Wrong - can skip elements or cause errors
   items = [1, 2, 3, 4, 5]
   for item in items:
       if item % 2 == 0:
           items.remove(item)  # Don't do this!
   
   # Right - iterate over copy or use list comprehension
   items = [item for item in items if item % 2 != 0]
   ```

2. **Unexpected list sharing**:
   ```python
   # Wrong - all sublists are the same object
   matrix = [[0] * 3] * 3
   matrix[0][0] = 1
   print(matrix)  # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
   
   # Right - create separate objects
   matrix = [[0] * 3 for _ in range(3)]
   matrix[0][0] = 1
   print(matrix)  # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
   ```

3. **Index errors**:
   ```python
   # Always check bounds
   def safe_get(lst, index, default=None):
       try:
           return lst[index]
       except IndexError:
           return default
   
   # Or use len() check
   if 0 <= index < len(my_list):
       value = my_list[index]
   ```

## Why Lists Matter in Functions

As emphasized in the [function-writing README](../README.md), lists are fundamental to Python programming because:

- **Data collection**: Most functions work with collections of data
- **Dynamic storage**: Lists grow and shrink as needed, perfect for real-world scenarios
- **Versatility**: Can store any type of object, making them incredibly flexible
- **Integration**: Work seamlessly with for loops, if statements, and other Python constructs
- **Performance**: Built-in methods are optimized for common operations

Lists are the backbone of data processing in Python. Whether you're building a shopping cart, processing user input, storing search results, or implementing algorithms, lists provide the dynamic, flexible storage you need.

Mastering lists - including their methods, mutability behavior, and performance characteristics - is essential for writing effective Python functions that can handle real-world data processing tasks.