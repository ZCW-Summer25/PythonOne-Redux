# Python Strings: Complete Guide

Strings are Python's fundamental data type for working with text. They're **immutable sequences** of characters that support a rich set of methods for manipulation, formatting, and analysis. Understanding strings deeply is essential for any Python programmer, as text processing is central to most applications.

## Understanding Strings

Strings in Python are **immutable sequences** of Unicode characters. Once created, you cannot change individual characters, but you can create new strings from existing ones:

```python
# Creating strings
single_quoted = 'Hello, World!'
double_quoted = "Hello, World!"
triple_quoted = """This is a
multi-line string"""

# Strings are immutable
text = "hello"
# text[0] = 'H'  # This would raise TypeError!

# But you can create new strings
new_text = 'H' + text[1:]  # "Hello"
print(new_text)
```

## String Creation Methods

```python
# Basic creation
greeting = "Hello"
name = 'Alice'

# From other types
number_str = str(42)           # "42"
float_str = str(3.14)          # "3.14"
list_str = str([1, 2, 3])      # "[1, 2, 3]"

# Empty string
empty = ""
also_empty = str()

# Repeated strings
dashes = "-" * 20              # "--------------------"
pattern = "abc" * 3            # "abcabcabc"

# From characters
chars = ['H', 'e', 'l', 'l', 'o']
word = ''.join(chars)          # "Hello"

# Raw strings (escape sequences not processed)
file_path = r"C:\Users\name\file.txt"  # Backslashes stay as-is
regex_pattern = r"\d+\.\d+"    # Useful for regex patterns
```

## String Literals and Escapes

```python
# Escape sequences
message = "She said, \"Hello!\""           # She said, "Hello!"
path = "C:\\Users\\name\\file.txt"         # C:\Users\name\file.txt
new_line = "Line 1\nLine 2"               # Line 1 (newline) Line 2
tab_separated = "Name\tAge\tCity"          # Name (tab) Age (tab) City

# Special characters
unicode_char = "\u2764"                    # ❤ (heart symbol)
newline = "\n"
tab = "\t"
backslash = "\\"
quote = "\""

# Multi-line strings
poem = """Roses are red,
Violets are blue,
Python is awesome,
And so are you!"""

# Raw strings ignore escape sequences
regex = r"\d+\.\d+"                       # \d+\.\d+ (literal backslashes)
windows_path = r"C:\Users\name\Documents"
```

## String Indexing and Slicing

### Indexing
```python
text = "Python"

# Positive indexing (0-based)
print(text[0])   # 'P' (first character)
print(text[2])   # 't'

# Negative indexing (from end)
print(text[-1])  # 'n' (last character)
print(text[-2])  # 'o' (second to last)

# Index out of range raises IndexError
# print(text[10])  # IndexError!
```

### Slicing
```python
text = "Hello, World!"

# Basic slicing [start:stop]
print(text[0:5])    # "Hello" (stop is exclusive)
print(text[:5])     # "Hello" (from beginning)
print(text[7:])     # "World!" (to end)
print(text[:])      # "Hello, World!" (entire string)

# Step slicing [start:stop:step]
print(text[::2])    # "Hlo ol!" (every 2nd character)
print(text[::-1])   # "!dlroW ,olleH" (reversed)

# Practical slicing examples
filename = "document.pdf"
name, extension = filename.rsplit('.', 1)  # "document", "pdf"
# Or using slicing if you know the pattern
name_alt = filename[:-4]        # "document"
extension_alt = filename[-3:]   # "pdf"
```

## String Methods

### Case Conversion
```python
text = "Hello, World!"

print(text.upper())       # "HELLO, WORLD!"
print(text.lower())       # "hello, world!"
print(text.title())       # "Hello, World!"
print(text.capitalize())  # "Hello, world!"
print(text.swapcase())    # "hELLO, wORLD!"

# Check case
print(text.isupper())     # False
print(text.islower())     # False
print(text.istitle())     # True
```

### Whitespace Handling
```python
messy_text = "  Hello, World!  \n\t"

print(messy_text.strip())       # "Hello, World!" (both ends)
print(messy_text.lstrip())      # "Hello, World!  \n\t" (left only)
print(messy_text.rstrip())      # "  Hello, World!" (right only)

# Strip specific characters
text = "...Hello, World!..."
print(text.strip('.'))          # "Hello, World!"

# Padding
text = "Hello"
print(text.ljust(10))           # "Hello     " (left justify)
print(text.rjust(10))           # "     Hello" (right justify)
print(text.center(10))          # "  Hello   " (center)
print(text.zfill(10))           # "00000Hello" (zero padding)
```

### Searching and Testing
```python
text = "Hello, World!"

# Check if string starts/ends with substring
print(text.startswith("Hello"))    # True
print(text.endswith("World!"))     # True
print(text.startswith(("Hi", "Hello")))  # True (tuple of options)

# Find substrings
print(text.find("World"))          # 7 (index where found)
print(text.find("Python"))         # -1 (not found)
print(text.index("World"))         # 7 (like find, but raises error if not found)

# Count occurrences
text = "hello hello hello"
print(text.count("hello"))         # 3
print(text.count("l"))             # 6

# Check string content
print("123".isdigit())             # True
print("abc".isalpha())             # True
print("abc123".isalnum())          # True
print("   ".isspace())             # True
print("hello world".islower())     # True
```

### Splitting and Joining
```python
# Splitting strings
sentence = "apple,banana,cherry"
fruits = sentence.split(",")       # ['apple', 'banana', 'cherry']

text = "Hello   World   Python"
words = text.split()               # ['Hello', 'World', 'Python'] (any whitespace)

# Split with limit
data = "one,two,three,four"
parts = data.split(",", 2)         # ['one', 'two', 'three,four']

# Split from right
path = "/home/user/documents/file.txt"
directory, filename = path.rsplit("/", 1)  # "/home/user/documents", "file.txt"

# Partition (split into exactly 3 parts)
email = "user@example.com"
username, sep, domain = email.partition("@")  # "user", "@", "example.com"

# Joining strings
words = ['Hello', 'World', 'Python']
sentence = " ".join(words)         # "Hello World Python"
csv_line = ",".join(words)         # "Hello,World,Python"

# Join non-strings (convert first)
numbers = [1, 2, 3, 4, 5]
number_string = ",".join(str(n) for n in numbers)  # "1,2,3,4,5"
```

### Replacing
```python
text = "Hello, World!"

# Basic replacement
new_text = text.replace("World", "Python")   # "Hello, Python!"

# Limit replacements
text = "hello hello hello"
new_text = text.replace("hello", "hi", 2)    # "hi hi hello"

# Translate characters (advanced replacement)
text = "Hello, World!"
translator = str.maketrans("aeiou", "AEIOU")
new_text = text.translate(translator)        # "HEllO, WOrld!"

# Remove characters
text = "Hello, World! 123"
clean_text = text.translate(str.maketrans("", "", "!123"))  # "Hello, World "
```

## String Formatting

### f-strings (Python 3.6+) - Recommended
```python
name = "Alice"
age = 30
score = 95.5

# Basic f-string formatting
message = f"Hello, {name}! You are {age} years old."
print(message)  # "Hello, Alice! You are 30 years old."

# Expression in f-strings
print(f"{name} scored {score:.1f}%")  # "Alice scored 95.5%"
print(f"Next year {name} will be {age + 1}")  # "Next year Alice will be 31"

# Formatting options
pi = 3.14159
print(f"Pi is approximately {pi:.2f}")        # "Pi is approximately 3.14"
print(f"Pi in scientific notation: {pi:.2e}") # "Pi in scientific notation: 3.14e+00"

large_number = 1234567
print(f"Large number: {large_number:,}")      # "Large number: 1,234,567"

# Alignment and padding
text = "Hello"
print(f"|{text:>10}|")    # "|     Hello|" (right aligned)
print(f"|{text:<10}|")    # "|Hello     |" (left aligned)
print(f"|{text:^10}|")    # "|  Hello   |" (centered)
print(f"|{text:*^10}|")   # "|**Hello***|" (centered with padding)
```

### .format() Method
```python
# Basic formatting
template = "Hello, {}! You are {} years old."
message = template.format("Alice", 30)

# Named placeholders
template = "Hello, {name}! You are {age} years old."
message = template.format(name="Alice", age=30)

# Positional and keyword arguments
template = "Hello, {0}! You are {age} years old and live in {0}."
message = template.format("Alice", age=30)

# Formatting specifications
pi = 3.14159
print("Pi is {:.2f}".format(pi))              # "Pi is 3.14"
print("Pi is {:10.2f}".format(pi))            # "Pi is       3.14"
print("Large number: {:,}".format(1234567))   # "Large number: 1,234,567"
```

### % Formatting (Old Style)
```python
# Basic % formatting (legacy, but still seen)
name = "Alice"
age = 30
message = "Hello, %s! You are %d years old." % (name, age)

# Named formatting
message = "Hello, %(name)s! You are %(age)d years old." % {"name": "Alice", "age": 30}
```

## Advanced String Operations

### String Validation
```python
def validate_email(email):
    """Simple email validation using string methods."""
    if "@" not in email:
        return False
    username, domain = email.split("@", 1)
    if not username or not domain:
        return False
    if "." not in domain:
        return False
    return True

# More comprehensive validation
def validate_input(text, min_length=1, max_length=100, allowed_chars=None):
    """Validate text input with various criteria."""
    if not min_length <= len(text) <= max_length:
        return False
    if allowed_chars and not all(c in allowed_chars for c in text):
        return False
    return True

# Usage
print(validate_email("user@example.com"))  # True
print(validate_email("invalid-email"))     # False
```

### Text Processing
```python
def clean_text(text):
    """Clean and normalize text."""
    # Remove extra whitespace and convert to lowercase
    cleaned = " ".join(text.strip().lower().split())
    
    # Remove punctuation (simple approach)
    import string
    cleaned = cleaned.translate(str.maketrans("", "", string.punctuation))
    
    return cleaned

def word_count(text):
    """Count words in text."""
    words = text.split()
    return len(words)

def get_initials(full_name):
    """Extract initials from full name."""
    names = full_name.strip().split()
    return "".join(name[0].upper() for name in names if name)

# Usage
text = "  Hello, World! This is Python.  "
print(clean_text(text))          # "hello world this is python"
print(word_count(text))          # 5
print(get_initials("John Doe"))  # "JD"
```

### String Templates
```python
from string import Template

# Template with named substitutions
template = Template("Hello, $name! Welcome to $place.")
message = template.substitute(name="Alice", place="Python")
print(message)  # "Hello, Alice! Welcome to Python."

# Safe substitution (won't raise error for missing values)
partial_message = template.safe_substitute(name="Alice")
print(partial_message)  # "Hello, Alice! Welcome to $place."

# Custom delimiter
custom_template = Template("Hello, %name! Welcome to %place.")
custom_template.delimiter = '%'
message = custom_template.substitute(name="Alice", place="Python")
```

## Working with Unicode

```python
# Unicode strings (default in Python 3)
unicode_text = "Hello, 世界! 🌍"
print(len(unicode_text))  # Character count, not byte count

# Encoding and decoding
text = "Hello, 世界!"
encoded = text.encode('utf-8')    # b'Hello, \xe4\xb8\x96\xe7\x95\x8c!'
decoded = encoded.decode('utf-8') # "Hello, 世界!"

# Normalize Unicode
import unicodedata

text = "café"  # Could be composed different ways
normalized = unicodedata.normalize('NFC', text)

# Check character properties
char = '5'
print(unicodedata.category(char))    # 'Nd' (decimal number)
print(unicodedata.name(char))        # 'DIGIT FIVE'
```

## Common String Patterns

### Path Manipulation
```python
# Simple path operations with strings
def get_file_extension(filename):
    """Get file extension from filename."""
    if '.' not in filename:
        return ""
    return filename.split('.')[-1].lower()

def change_extension(filename, new_ext):
    """Change file extension."""
    if '.' not in filename:
        return f"{filename}.{new_ext}"
    base = filename.rsplit('.', 1)[0]
    return f"{base}.{new_ext}"

print(get_file_extension("document.pdf"))      # "pdf"
print(change_extension("file.txt", "bak"))     # "file.bak"
```

### CSV Processing
```python
def parse_csv_line(line):
    """Simple CSV line parser."""
    # Handle quoted fields with commas
    fields = []
    current_field = ""
    in_quotes = False
    
    for char in line:
        if char == '"':
            in_quotes = not in_quotes
        elif char == ',' and not in_quotes:
            fields.append(current_field.strip())
            current_field = ""
        else:
            current_field += char
    
    fields.append(current_field.strip())  # Add last field
    return fields

# Usage
csv_line = 'John,25,"New York, NY",Engineer'
fields = parse_csv_line(csv_line)
print(fields)  # ['John', '25', 'New York, NY', 'Engineer']
```

### Text Analysis
```python
def analyze_text(text):
    """Analyze text and return statistics."""
    words = text.split()
    
    return {
        'character_count': len(text),
        'word_count': len(words),
        'sentence_count': text.count('.') + text.count('!') + text.count('?'),
        'average_word_length': sum(len(word) for word in words) / len(words) if words else 0,
        'most_common_word': max(set(words), key=words.count) if words else None
    }

# Usage
text = "Hello world! This is a test. Hello again."
stats = analyze_text(text)
print(stats)
```

## Performance Considerations

### Efficient String Building
```python
# Inefficient: String concatenation in loop
# result = ""
# for i in range(1000):
#     result += str(i) + ","  # Creates new string each time!

# Efficient: Use join()
parts = [str(i) for i in range(1000)]
result = ",".join(parts)

# For small, known concatenations, f-strings are fine
name = "Alice"
greeting = f"Hello, {name}!"  # This is efficient
```

### String Interning
```python
# Python automatically interns some strings
a = "hello"
b = "hello"
print(a is b)  # True - same object in memory

# Manual interning for frequently used strings
import sys
big_string = "very long string that will be used frequently" * 100
interned = sys.intern(big_string)
```

## Common Pitfalls

1. **Mutability confusion**:
   ```python
   # Strings are immutable!
   text = "hello"
   # text[0] = 'H'  # TypeError!
   
   # Create new string instead
   text = 'H' + text[1:]  # "Hello"
   ```

2. **Case sensitivity**:
   ```python
   # String comparisons are case-sensitive
   print("Hello" == "hello")  # False
   
   # Use lower() for case-insensitive comparison
   print("Hello".lower() == "hello".lower())  # True
   ```

3. **Unicode vs bytes confusion**:
   ```python
   # In Python 3, strings are Unicode by default
   text = "Hello"
   print(type(text))  # <class 'str'>
   
   # Encoding produces bytes
   encoded = text.encode('utf-8')
   print(type(encoded))  # <class 'bytes'>
   
   # Don't mix them inappropriately
   # result = text + encoded  # TypeError!
   ```

4. **Inefficient string building**:
   ```python
   # Don't do this for many concatenations
   result = ""
   for item in large_list:
       result += str(item)  # Inefficient!
   
   # Do this instead
   result = "".join(str(item) for item in large_list)
   ```

## Why Strings Matter in Functions

As highlighted in the [function-writing README](../README.md), strings are central to Python programming because:

- **User interfaces**: Almost all user interaction involves text
- **Data processing**: Configuration files, CSV data, JSON, XML all use text
- **Communication**: APIs, databases, file systems all use string-based protocols
- **Validation**: Input validation, data cleaning, format checking
- **Reporting**: Generating human-readable output, logs, reports

Strings are the bridge between human-readable information and computer processing. Whether you're building web applications, data analysis tools, automation scripts, or command-line utilities, you'll constantly work with strings.

Mastering string manipulation - including formatting, validation, parsing, and Unicode handling - is essential for creating robust, user-friendly Python functions that can handle real-world text processing tasks effectively.