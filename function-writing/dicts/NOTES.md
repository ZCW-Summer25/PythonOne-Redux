# Python Dictionaries: Complete Guide

Dictionaries are Python's implementation of associative arrays or hash maps. They store key-value pairs and provide extremely fast lookups, making them one of the most important and frequently used data structures in Python. Understanding dictionaries deeply is essential for effective Python programming.

## Understanding Dictionaries

Dictionaries are **unordered collections** of key-value pairs that are **mutable**. Since Python 3.7, they maintain insertion order as an implementation detail, and since Python 3.8, this is guaranteed by the language specification:

```python
# Creating dictionaries
empty_dict = {}
also_empty = dict()

# Dictionary with initial values
student = {'name': 'Alice', 'age': 20, 'grade': 'A'}
mixed_types = {'string_key': 'value', 1: 'integer key', (1, 2): 'tuple key'}

# Dictionary comprehension
squares = {x: x**2 for x in range(5)}  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# From other iterables
pairs = [('a', 1), ('b', 2), ('c', 3)]
from_pairs = dict(pairs)  # {'a': 1, 'b': 2, 'c': 3}

# Using zip
keys = ['name', 'age', 'city']
values = ['Bob', 25, 'New York']
person = dict(zip(keys, values))  # {'name': 'Bob', 'age': 25, 'city': 'New York'}
```

## Key Requirements

Dictionary keys must be **immutable** and **hashable**:

```python
# Valid keys (immutable types)
valid_dict = {
    'string': 1,           # Strings
    42: 2,                 # Integers
    3.14: 3,               # Floats
    True: 4,               # Booleans
    (1, 2): 5,             # Tuples (if they contain only immutable elements)
    frozenset([1, 2]): 6   # Frozen sets
}

# Invalid keys (mutable types) - these would raise TypeError
# invalid_dict = {
#     [1, 2]: 'list',      # Lists are mutable
#     {'a': 1}: 'dict',    # Dictionaries are mutable
#     {1, 2}: 'set'        # Sets are mutable
# }

# Mixed tuple keys
coordinates = {
    (0, 0): 'origin',
    (1, 2): 'point A',
    (3, 4): 'point B'
}
```

## Accessing Dictionary Values

### Basic Access
```python
student = {'name': 'Alice', 'age': 20, 'major': 'Computer Science'}

# Direct access with []
print(student['name'])  # 'Alice'
print(student['age'])   # 20

# KeyError if key doesn't exist
# print(student['gpa'])  # KeyError: 'gpa'

# Safe access with get()
print(student.get('name'))        # 'Alice'
print(student.get('gpa'))         # None
print(student.get('gpa', 0.0))    # 0.0 (custom default)

# Check if key exists
if 'gpa' in student:
    print(f"GPA: {student['gpa']}")
else:
    print("GPA not recorded")
```

### Advanced Access Patterns
```python
# setdefault() - get value or set default if missing
scores = {'alice': 95, 'bob': 87}
charlie_score = scores.setdefault('charlie', 0)  # Adds 'charlie': 0 if not present
print(scores)  # {'alice': 95, 'bob': 87, 'charlie': 0}

# Using defaultdict for automatic defaults
from collections import defaultdict
word_counts = defaultdict(int)  # Default value is 0
word_counts['hello'] += 1  # Automatically creates entry with value 0, then increments
print(word_counts)  # defaultdict(<class 'int'>, {'hello': 1})

# Nested dictionary access with get() chaining
data = {'user': {'profile': {'name': 'Alice'}}}
name = data.get('user', {}).get('profile', {}).get('name', 'Unknown')
print(name)  # 'Alice'
```

## Modifying Dictionaries

### Adding and Updating
```python
student = {'name': 'Alice', 'age': 20}

# Add new key-value pairs
student['major'] = 'Computer Science'
student['gpa'] = 3.8
print(student)  # {'name': 'Alice', 'age': 20, 'major': 'Computer Science', 'gpa': 3.8}

# Update existing values
student['age'] = 21
student['gpa'] = 3.9

# update() method - merge another dictionary
additional_info = {'year': 'Junior', 'credits': 90}
student.update(additional_info)
print(student)

# update() with keyword arguments
student.update(semester='Fall', advisor='Dr. Smith')

# update() with list of pairs
student.update([('scholarship', True), ('honor_roll', True)])
```

### Removing Items
```python
student = {'name': 'Alice', 'age': 21, 'major': 'CS', 'gpa': 3.9, 'year': 'Junior'}

# Remove specific key with del
del student['year']
print(student)

# pop() - remove and return value
gpa = student.pop('gpa')
print(f"Removed GPA: {gpa}")  # Removed GPA: 3.9
print(student)

# pop() with default
credits = student.pop('credits', 0)  # Returns 0 if 'credits' not found
print(f"Credits: {credits}")  # Credits: 0

# popitem() - remove and return arbitrary key-value pair
key, value = student.popitem()
print(f"Removed {key}: {value}")

# clear() - remove all items
student.clear()
print(student)  # {}
```

## Dictionary Methods and Operations

### Getting Keys, Values, and Items
```python
grades = {'math': 95, 'english': 87, 'science': 92, 'history': 89}

# Get all keys
keys = grades.keys()
print(list(keys))  # ['math', 'english', 'science', 'history']

# Get all values
values = grades.values()
print(list(values))  # [95, 87, 92, 89]

# Get all key-value pairs
items = grades.items()
print(list(items))  # [('math', 95), ('english', 87), ('science', 92), ('history', 89)]

# These return dictionary views, not lists
print(type(keys))    # <class 'dict_keys'>
print(type(values))  # <class dict_values'>
print(type(items))   # <class 'dict_items'>

# Views are dynamic - they update when dictionary changes
grades['art'] = 94
print(list(keys))  # ['math', 'english', 'science', 'history', 'art']
```

### Iteration Patterns
```python
grades = {'math': 95, 'english': 87, 'science': 92}

# Iterate over keys (default)
for subject in grades:
    print(f"{subject}: {grades[subject]}")

# Explicitly iterate over keys
for subject in grades.keys():
    print(f"Subject: {subject}")

# Iterate over values
for grade in grades.values():
    print(f"Grade: {grade}")

# Iterate over key-value pairs
for subject, grade in grades.items():
    print(f"{subject}: {grade}")

# With enumerate for indexing
for i, (subject, grade) in enumerate(grades.items()):
    print(f"{i+1}. {subject}: {grade}")
```

## Dictionary Comprehensions

Dictionary comprehensions provide a concise way to create dictionaries:

### Basic Syntax
```python
# Basic pattern: {key_expr: value_expr for item in iterable}
squares = {x: x**2 for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Transform existing dictionary
grades = {'alice': 85, 'bob': 92, 'charlie': 78}
letter_grades = {name: 'A' if score >= 90 else 'B' if score >= 80 else 'C' 
                 for name, score in grades.items()}
print(letter_grades)  # {'alice': 'B', 'bob': 'A', 'charlie': 'C'}

# From two lists
names = ['alice', 'bob', 'charlie']
ages = [25, 30, 35]
people = {name: age for name, age in zip(names, ages)}
print(people)  # {'alice': 25, 'bob': 30, 'charlie': 35}
```

### With Conditions
```python
# Filter with condition: {key_expr: value_expr for item in iterable if condition}
numbers = range(10)
even_squares = {x: x**2 for x in numbers if x % 2 == 0}
print(even_squares)  # {0: 0, 2: 4, 4: 16, 6: 36, 8: 64}

# Filter existing dictionary
grades = {'alice': 85, 'bob': 92, 'charlie': 78, 'diana': 96}
high_grades = {name: score for name, score in grades.items() if score >= 90}
print(high_grades)  # {'bob': 92, 'diana': 96}

# Complex transformations
words = ['hello', 'world', 'python', 'programming']
word_info = {word: {'length': len(word), 'uppercase': word.upper()} 
             for word in words if len(word) > 4}
print(word_info)  # {'hello': {...}, 'python': {...}, 'programming': {...}}
```

### Nested Dictionary Comprehensions
```python
# Create multiplication table
multiplication_table = {i: {j: i*j for j in range(1, 6)} for i in range(1, 6)}
print(multiplication_table[3])  # {1: 3, 2: 6, 3: 9, 4: 12, 5: 15}

# Group words by length
words = ['cat', 'dog', 'elephant', 'bird', 'fish']
by_length = {length: [word for word in words if len(word) == length] 
             for length in set(len(word) for word in words)}
print(by_length)  # {3: ['cat', 'dog'], 4: ['bird', 'fish'], 8: ['elephant']}
```

## Advanced Dictionary Operations

### Merging Dictionaries
```python
dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}
dict3 = {'b': 20, 'e': 5}  # Note: 'b' conflicts with dict1

# Python 3.9+ dictionary union operators
merged = dict1 | dict2
print(merged)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Union with conflict resolution (right side wins)
merged_with_conflict = dict1 | dict3
print(merged_with_conflict)  # {'a': 1, 'b': 20, 'e': 5}

# In-place union
dict1 |= dict2
print(dict1)  # {'a': 1, 'b': 2, 'c': 3, 'd': 4}

# Pre-3.9 methods
# Using update()
result = dict1.copy()
result.update(dict2)

# Using unpacking (Python 3.5+)
merged_unpacked = {**dict1, **dict2, **dict3}
print(merged_unpacked)  # {'a': 1, 'b': 20, 'c': 3, 'd': 4, 'e': 5}

# Using dict() constructor
merged_constructor = dict(dict1, **dict2)
```

### Dictionary Set Operations
```python
dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'b': 20, 'c': 30, 'd': 4}

# Keys comparison
common_keys = dict1.keys() & dict2.keys()
print(common_keys)  # {'b', 'c'}

unique_to_dict1 = dict1.keys() - dict2.keys()
print(unique_to_dict1)  # {'a'}

all_keys = dict1.keys() | dict2.keys()
print(all_keys)  # {'a', 'b', 'c', 'd'}

# Items comparison
common_items = dict1.items() & dict2.items()
print(common_items)  # set() (no common key-value pairs)

dict1_alt = {'a': 1, 'b': 2, 'c': 3}
dict2_alt = {'b': 2, 'c': 3, 'd': 4}
common_items_alt = dict1_alt.items() & dict2_alt.items()
print(common_items_alt)  # {('b', 2), ('c', 3)}
```

### Sorting Dictionaries
```python
grades = {'alice': 85, 'bob': 92, 'charlie': 78, 'diana': 96}

# Sort by keys
sorted_by_keys = dict(sorted(grades.items()))
print(sorted_by_keys)  # {'alice': 85, 'bob': 92, 'charlie': 78, 'diana': 96}

# Sort by values
sorted_by_values = dict(sorted(grades.items(), key=lambda item: item[1]))
print(sorted_by_values)  # {'charlie': 78, 'alice': 85, 'bob': 92, 'diana': 96}

# Sort by values (descending)
sorted_by_values_desc = dict(sorted(grades.items(), key=lambda item: item[1], reverse=True))
print(sorted_by_values_desc)  # {'diana': 96, 'bob': 92, 'alice': 85, 'charlie': 78}

# Get top N by value
top_2 = dict(sorted(grades.items(), key=lambda item: item[1], reverse=True)[:2])
print(top_2)  # {'diana': 96, 'bob': 92}
```

## Nested Dictionaries

Working with dictionaries that contain other dictionaries:

```python
# Nested dictionary structure
company = {
    'employees': {
        'alice': {'age': 30, 'department': 'engineering', 'salary': 75000},
        'bob': {'age': 25, 'department': 'marketing', 'salary': 55000},
        'charlie': {'age': 35, 'department': 'engineering', 'salary': 85000}
    },
    'departments': {
        'engineering': {'budget': 500000, 'head': 'alice'},
        'marketing': {'budget': 200000, 'head': 'bob'}
    }
}

# Access nested values
alice_salary = company['employees']['alice']['salary']
print(f"Alice's salary: ${alice_salary}")  # Alice's salary: $75000

# Safe nested access
def get_nested(dictionary, keys, default=None):
    """Safely get nested dictionary value."""
    for key in keys:
        if isinstance(dictionary, dict) and key in dictionary:
            dictionary = dictionary[key]
        else:
            return default
    return dictionary

# Usage
salary = get_nested(company, ['employees', 'alice', 'salary'], 0)
nonexistent = get_nested(company, ['employees', 'david', 'age'], 'Unknown')
print(f"Salary: ${salary}, Non-existent: {nonexistent}")

# Modify nested values
company['employees']['alice']['salary'] = 80000
print(f"Alice's new salary: ${company['employees']['alice']['salary']}")

# Add new nested structure
company['employees']['david'] = {
    'age': 28, 
    'department': 'sales', 
    'salary': 60000
}
```

## Common Dictionary Patterns

### Counting and Frequency Analysis
```python
# Count character frequency
text = "hello world"
char_count = {}
for char in text:
    char_count[char] = char_count.get(char, 0) + 1
print(char_count)  # {'h': 1, 'e': 1, 'l': 3, 'o': 2, ' ': 1, 'w': 1, 'r': 1, 'd': 1}

# Using setdefault
char_count_alt = {}
for char in text:
    char_count_alt.setdefault(char, 0)
    char_count_alt[char] += 1

# Using defaultdict
from collections import defaultdict
char_count_defaultdict = defaultdict(int)
for char in text:
    char_count_defaultdict[char] += 1

# Using Counter (most convenient)
from collections import Counter
char_count_counter = Counter(text)
print(char_count_counter.most_common(3))  # [('l', 3), ('o', 2), ('h', 1)]
```

### Grouping Data
```python
# Group students by grade level
students = [
    {'name': 'Alice', 'grade': 'A', 'year': 'Junior'},
    {'name': 'Bob', 'grade': 'B', 'year': 'Senior'},
    {'name': 'Charlie', 'grade': 'A', 'year': 'Junior'},
    {'name': 'Diana', 'grade': 'C', 'year': 'Senior'}
]

# Group by year
by_year = {}
for student in students:
    year = student['year']
    if year not in by_year:
        by_year[year] = []
    by_year[year].append(student)
print(by_year)

# Using setdefault
by_grade = {}
for student in students:
    grade = student['grade']
    by_grade.setdefault(grade, []).append(student)

# Using defaultdict
from collections import defaultdict
by_year_defaultdict = defaultdict(list)
for student in students:
    by_year_defaultdict[student['year']].append(student)
```

### Creating Lookup Tables
```python
# Create lookup table from list of objects
products = [
    {'id': 1, 'name': 'Laptop', 'price': 999.99},
    {'id': 2, 'name': 'Mouse', 'price': 25.99},
    {'id': 3, 'name': 'Keyboard', 'price': 79.99}
]

# Create ID to product mapping
product_lookup = {product['id']: product for product in products}
print(product_lookup[2])  # {'id': 2, 'name': 'Mouse', 'price': 25.99}

# Create name to price mapping
price_lookup = {product['name']: product['price'] for product in products}
print(f"Laptop costs ${price_lookup['Laptop']}")  # Laptop costs $999.99

# Multiple field lookup
complex_lookup = {
    (product['name'], product['id']): product['price'] 
    for product in products
}
```

### Caching and Memoization
```python
# Simple memoization using dictionary
fibonacci_cache = {}

def fibonacci(n):
    if n in fibonacci_cache:
        return fibonacci_cache[n]
    
    if n <= 1:
        result = n
    else:
        result = fibonacci(n-1) + fibonacci(n-2)
    
    fibonacci_cache[n] = result
    return result

# Using functools.lru_cache (recommended)
from functools import lru_cache

@lru_cache(maxsize=128)
def fibonacci_cached(n):
    if n <= 1:
        return n
    return fibonacci_cached(n-1) + fibonacci_cached(n-2)
```

## Dictionary Performance

### Time Complexity
- **Access/Search**: O(1) average case, O(n) worst case
- **Insertion**: O(1) average case, O(n) worst case
- **Deletion**: O(1) average case, O(n) worst case
- **Iteration**: O(n) for all keys/values/items

### Memory Considerations
```python
import sys

# Dictionaries have overhead compared to lists
small_dict = {'a': 1, 'b': 2, 'c': 3}
small_list = [('a', 1), ('b', 2), ('c', 3)]

print(f"Dictionary size: {sys.getsizeof(small_dict)} bytes")
print(f"List size: {sys.getsizeof(small_list)} bytes")

# But provide much faster lookups
# Dictionary lookup: O(1)
# List lookup: O(n)
```

### Best Practices for Performance
```python
# Use dict.get() instead of checking membership
# Slow
if key in my_dict:
    value = my_dict[key]
else:
    value = default

# Fast
value = my_dict.get(key, default)

# Use dict.setdefault() for initialization
# Slow
if key not in my_dict:
    my_dict[key] = []
my_dict[key].append(value)

# Fast
my_dict.setdefault(key, []).append(value)

# Use dictionary comprehensions for transformations
# Readable and efficient
result = {k: transform(v) for k, v in source_dict.items()}
```

## Common Pitfalls

1. **Modifying dictionary during iteration**:
   ```python
   # Wrong - can cause runtime errors
   data = {'a': 1, 'b': 2, 'c': 3}
   for key in data:
       if data[key] == 2:
           del data[key]  # RuntimeError!
   
   # Right - iterate over copy
   data = {'a': 1, 'b': 2, 'c': 3}
   for key in list(data.keys()):  # Convert to list first
       if data[key] == 2:
           del data[key]
   
   # Or use dictionary comprehension
   data = {k: v for k, v in data.items() if v != 2}
   ```

2. **Using mutable objects as keys**:
   ```python
   # Wrong - lists are mutable
   # cache = {[1, 2]: 'value'}  # TypeError!
   
   # Right - use immutable types
   cache = {(1, 2): 'value'}  # Tuples are immutable
   cache = {'1,2': 'value'}   # Strings are immutable
   ```

3. **Expecting specific ordering (pre-3.7)**:
   ```python
   # In Python < 3.7, dictionaries were unordered
   # Don't rely on key order in older versions
   
   # Use collections.OrderedDict for guaranteed order
   from collections import OrderedDict
   ordered = OrderedDict([('first', 1), ('second', 2)])
   ```

## Advanced Dictionary Types

### defaultdict
```python
from collections import defaultdict

# Automatically creates missing values
dd = defaultdict(list)
dd['key1'].append('value')  # No KeyError
print(dd)  # defaultdict(<class 'list'>, {'key1': ['value']})

# With custom default factory
def default_value():
    return {'count': 0, 'items': []}

dd_custom = defaultdict(default_value)
dd_custom['user1']['count'] = 5
print(dd_custom)
```

### Counter
```python
from collections import Counter

# Count items in iterable
words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'banana']
word_count = Counter(words)
print(word_count)  # Counter({'banana': 3, 'apple': 2, 'cherry': 1})

# Most common items
print(word_count.most_common(2))  # [('banana', 3), ('apple', 2)]

# Counter arithmetic
count1 = Counter(['a', 'b', 'c', 'a'])
count2 = Counter(['a', 'b', 'b'])
print(count1 + count2)  # Counter({'a': 3, 'b': 3, 'c': 1})
print(count1 - count2)  # Counter({'c': 1, 'a': 1})
```

### OrderedDict (mainly for Python < 3.7)
```python
from collections import OrderedDict

# Maintains insertion order (now built into regular dict)
od = OrderedDict([('first', 1), ('second', 2), ('third', 3)])

# Move to end
od.move_to_end('first')
print(od)  # OrderedDict([('second', 2), ('third', 3), ('first', 1)])

# Pop from either end
last_key, last_value = od.popitem(last=True)   # Pop from end
first_key, first_value = od.popitem(last=False) # Pop from beginning
```

## Why Dictionaries Matter in Functions

As emphasized in the [function-writing README](../README.md), dictionaries are fundamental to Python programming because:

- **Fast lookups**: O(1) average case makes them perfect for caching and mapping
- **Data organization**: Group related data together with meaningful keys
- **Configuration**: Store settings and parameters in a readable format
- **APIs and JSON**: Perfect match for web APIs and data interchange formats
- **Database-like operations**: Query, filter, and transform data efficiently
- **Flexible structure**: Can represent complex, nested data structures

Dictionaries are essential for:
- **Web development**: Handling JSON data, request parameters, and configurations
- **Data analysis**: Grouping, counting, and organizing datasets
- **Algorithms**: Implementing hash tables, caches, and lookup structures
- **System administration**: Configuration files, environment variables
- **Game development**: Player stats, game state, item inventories

Mastering dictionaries - including their methods, comprehensions, and performance characteristics - is crucial for writing effective Python functions that can organize and process data efficiently. They're the go-to data structure when you need to associate keys with values and perform fast lookups.