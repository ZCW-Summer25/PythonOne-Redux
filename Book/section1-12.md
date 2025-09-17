# Python Programming for Complete Beginners

*A Comprehensive Guide to Learning Python from Zero*

*Zip Code Wilmington*

---

## Table of Contents


 <ul style="list-style-type: none;">

<li>**Section 1:** Basic Syntax and Running Python ........................... 3</li>
<li>**Section 2:** Variables and Basic Data Types ............................ 5</li>
<li>**Section 3:** Basic Input and Output ..................................... 7</li>
<li>**Section 4:** String Manipulation and Methods ........................... 9</li>
<li>**Section 5:** Basic Operators ............................................ 11</li>
<li>**Section 6:** Conditional Statements .................................... 13</li>
<li>**Section 7:** Loops ...................................................... 15</li>
<li>**Section 8:** Lists and List Methods .................................... 18</li>
<li>**Section 9:** Functions .................................................. 21</li>
<li>**Section 10:** Dictionaries and Tuples ................................. 24</li>
<li>**Section 11:** File Input/Output ........................................ 26</li>
<li>**Section 12:** Error Handling and Debugging ............................ 28</li>
</ul>

---

## Introduction

Welcome to Python programming! This guide is designed specifically for adults with no prior programming experience who want to learn Python fundamentals. Python is an excellent first programming language because of its clear, readable syntax that closely resembles natural English.

**What you'll learn:** By the end of this guide, you'll understand core programming concepts and be able to write Python programs that process data, interact with users, and solve real-world problems.

**Prerequisites:** Basic computer literacy and the ability to install software on your computer.

---

# Section 1: Basic Syntax and Running Python

## Introduction

Python is a programming language that lets you give instructions to computers. Unlike human languages, Python has very specific rules about how you write these instructions. Learning Python's basic syntax is like learning the grammar rules of a new language—once you understand them, you can start building more complex ideas.

## Core Concepts

**Installation and Setup**: Before writing Python code, you need to install Python on your computer. Visit python.org and download the latest version (3.11 or newer). During installation, make sure to check "Add Python to PATH."

**The Python Interpreter**: Python is an interpreted language, meaning your code is executed line by line. You can run Python in two ways: interactively (typing commands one at a time) or by running complete programs saved in files.

**Indentation Matters**: Unlike many programming languages that use braces `{}` to group code, Python uses indentation (spaces or tabs). This makes Python code look clean and organized, but it means you must be consistent with your spacing.

**Comments**: Use the `#` symbol to add comments—notes that explain your code to humans. The computer ignores everything after `#` on a line.

**Case Sensitivity**: Python distinguishes between uppercase and lowercase letters. `name` and `Name` are different to Python.

## Code Examples

**Running Your First Program**:
```python
# This is a comment - Python ignores this line
print("Hello, World!")  # This prints text to the screen
```

**Understanding Indentation**:
```python
# Correct indentation (we'll learn more about 'if' statements later)
if 5 > 3:
    print("Five is greater than three")
    print("This line is also indented")

# Incorrect - would cause an IndentationError
# if 5 > 3:
# print("This would cause an error")
```

**Interactive vs Script Mode**:
```python
# In interactive mode (Python shell), you can type:
>>> 2 + 2
4
>>> print("Python is fun!")
Python is fun!

# In script mode, save this in a file called 'my_program.py':
print("This is my first Python program")
print("I can write multiple lines")
result = 10 * 5
print("10 times 5 equals", result)
```

**Basic File Structure**:
```python
# my_first_program.py
# Author: Your Name
# Date: Today's Date

# This program demonstrates basic Python syntax
print("Welcome to Python!")

# You can do math
number1 = 15
number2 = 7
sum_result = number1 + number2
print("15 + 7 =", sum_result)

# You can repeat actions
print("Python" * 3)  # Prints: PythonPythonPython
```

## Common Mistakes

**Forgetting Quotes**: Text (strings) must be enclosed in quotes. `print(Hello)` causes an error, but `print("Hello")` works correctly.

**Inconsistent Indentation**: Mixing tabs and spaces, or using different amounts of indentation, causes IndentationError. Choose either 4 spaces or 1 tab and stick with it throughout your program.

**Case Errors**: Writing `Print("hello")` instead of `print("hello")` causes a NameError because Python can't find a function called `Print`.

## Practice Challenge

Create a file called `introduction.py`. Write a program that prints your name, your favorite color, and calculates your age in days (multiply your age in years by 365). Add comments explaining each line.

## Moving Forward

Now that you understand Python's basic syntax rules, you're ready to learn about storing information using variables and data types.

---

# Section 2: Variables and Basic Data Types

## Introduction

Variables are like labeled boxes where you can store different types of information. In Python, you can store numbers, text, true/false values, and more. Understanding data types helps you know what operations you can perform with your stored information and how Python will handle it.

## Core Concepts

**Variables**: A variable is a name that refers to a value stored in memory. Think of it as a label on a box. You create variables using the assignment operator `=`. The name goes on the left, the value on the right.

**Integer (int)**: Whole numbers like -3, 0, 42, 1000. Integers can be positive, negative, or zero, and they don't have decimal points.

**Float**: Numbers with decimal points like 3.14, -0.5, 100.0. Even if the decimal part is zero (like 100.0), Python treats it as a float.

**String (str)**: Text data enclosed in quotes. You can use single quotes ('hello') or double quotes ("hello")—both work the same way. Strings can contain letters, numbers, spaces, and special characters.

**Boolean (bool)**: True or false values. In Python, these are written as `True` and `False` (notice the capital letters). Booleans are often the result of comparisons.

**Dynamic Typing**: Unlike some languages, Python automatically determines the type of data you're storing. You don't need to declare what type a variable will hold—Python figures it out from the value you assign.

**Variable Naming Rules**: Variable names must start with a letter or underscore, can contain letters, numbers, and underscores, and cannot be Python keywords like `if`, `for`, or `while`.

## Code Examples

**Creating and Using Variables**:
```python
# Integer variables
age = 25
temperature = -5
score = 0

# Float variables
height = 5.8
price = 19.99
pi = 3.14159

# String variables
name = "Alice"
city = 'New York'
message = "Welcome to Python!"

# Boolean variables
is_student = True
has_license = False

# Using variables
print("My name is", name)
print("I am", age, "years old")
print("My height is", height, "feet")
```

**Variable Reassignment**:
```python
# Variables can change values and types
counter = 10        # counter is an integer
print(counter)      # Prints: 10

counter = 25        # Now counter has a different integer value
print(counter)      # Prints: 25

counter = "twenty"  # Now counter is a string!
print(counter)      # Prints: twenty
```

**Type Checking and Conversion**:
```python
# Check the type of a variable
age = 30
name = "Bob"
height = 6.2
is_tall = True

print(type(age))      # <class 'int'>
print(type(name))     # <class 'str'>
print(type(height))   # <class 'float'>
print(type(is_tall))  # <class 'bool'>

# Convert between types
age_string = str(age)           # "30"
height_integer = int(height)   # 6 (decimal part removed)
age_float = float(age)         # 30.0

print("I am " + age_string + " years old")  # String concatenation
```

**Working with Multiple Variables**:
```python
# Multiple assignment
x, y, z = 10, 20, 30
print(x, y, z)  # Prints: 10 20 30

# Same value to multiple variables
a = b = c = 100
print(a, b, c)  # Prints: 100 100 100

# Swapping variables (Python makes this easy!)
first = "Hello"
second = "World"
first, second = second, first  # Swap the values
print(first, second)  # Prints: World Hello
```

## Common Mistakes

**Using Undefined Variables**: Trying to use a variable before creating it causes a NameError. Always assign a value to a variable before using it.

**Confusing Strings and Numbers**: Writing `age = "25"` creates a string, not a number. You can't do math with `"25"`, but you can with `25`.

**Invalid Variable Names**: Names like `2name`, `my-variable`, or `class` won't work. Use names like `name2`, `my_variable`, or `student_class` instead.

**Quote Mismatches**: Starting a string with a double quote and ending with a single quote causes a SyntaxError. Be consistent: `"hello"` or `'hello'`, not `"hello'`.

## Practice Challenge

Create variables for a person's information: first name, last name, age, height in inches, and whether they're a student. Print a sentence using all these variables, then convert the age to a string and the height to an integer. Print the types of your original and converted variables.

## Moving Forward

Now that you can store different types of data in variables, let's learn how to get input from users and display output in useful ways.

---

# Section 3: Basic Input and Output

## Introduction

Programs become much more interesting when they can interact with users. Input allows your program to receive information from the user, while output displays results back to them. These two concepts form the foundation of user interaction in programming.

## Core Concepts

**The print() Function**: This is Python's main way to display information. It can print text, numbers, variables, and combinations of all three. By default, `print()` adds a new line after each output and separates multiple items with spaces.

**The input() Function**: This function pauses your program and waits for the user to type something and press Enter. Whatever the user types is returned as a string, which you can store in a variable or use immediately.

**Input is Always a String**: No matter what the user types—numbers, words, or symbols—`input()` always returns a string. If you need a number, you must convert it using `int()` or `float()`.

**Formatting Output**: You can control how your output looks using string formatting. The most modern and readable way is using f-strings (formatted string literals), which let you embed variables directly inside strings.

**Prompts**: When using `input()`, you can provide a prompt—a message that tells the user what to enter. This makes your program more user-friendly.

## Code Examples

**Basic Output with print()**:
```python
# Simple printing
print("Hello, World!")
print(42)
print(3.14159)

# Printing multiple items
name = "Sarah"
age = 28
print("Name:", name, "Age:", age)

# Print with custom separators and endings
print("A", "B", "C", sep="-")          # Prints: A-B-C
print("Hello", end=" ")                 # No new line
print("World!")                        # Prints: Hello World!

# Printing empty lines
print()  # Just creates a blank line
print("This comes after a blank line")
```

**Getting Input from Users**:
```python
# Basic input
name = input("What is your name? ")
print("Hello,", name)

# Input always returns strings
age_string = input("How old are you? ")
print("You entered:", age_string)
print("Type of input:", type(age_string))  # Always <class 'str'>

# Converting input to numbers
age = int(input("Enter your age: "))
height = float(input("Enter your height in feet: "))

# Using the converted numbers
print("Next year you will be", age + 1)
print("Your height in inches is", height * 12)
```

**String Formatting with f-strings**:
```python
# Basic f-string usage
name = "Tom"
age = 35
print(f"My name is {name} and I am {age} years old")

# f-strings with calculations
length = 10
width = 5
print(f"The area of a {length}x{width} rectangle is {length * width}")

# f-strings with formatting
price = 19.99
print(f"The price is ${price:.2f}")  # Shows exactly 2 decimal places

# Combining input and f-strings
first = input("Enter your first name: ")
last = input("Enter your last name: ")
print(f"Your full name is {first} {last}")
```

**Creating Interactive Programs**:
```python
# A simple calculator program
print("Welcome to the Simple Calculator!")
print("=" * 30)  # Prints a line of equals signs

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Perform calculations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

# Display results nicely
print(f"\nResults:")
print(f"{num1} + {num2} = {addition}")
print(f"{num1} - {num2} = {subtraction}")
print(f"{num1} × {num2} = {multiplication}")
print(f"{num1} ÷ {num2} = {division:.2f}")
```

## Common Mistakes

**Forgetting to Convert Input**: Trying to do math with `input()` results without converting to `int()` or `float()` leads to unexpected behavior. `"5" + "3"` equals `"53"`, not `8`.

**Converting Non-Numeric Input**: If a user enters "hello" and you try `int("hello")`, Python raises a ValueError. We'll learn to handle this gracefully in the error handling Section.

**Missing Quotes in print()**: Writing `print(Hello)` instead of `print("Hello")` causes a NameError unless `Hello` is a defined variable.

**f-string Syntax Errors**: Forgetting the `f` before the quotes (`"My name is {name}"` instead of `f"My name is {name}"`) prints the literal text with braces instead of substituting the variable.

## Practice Challenge

Write a program that asks the user for their name, birth year, and favorite color. Calculate their age (assuming it's 2024) and display a personalized message using f-strings. The message should include all the information they provided plus their calculated age.

## Moving Forward

With input and output mastered, you're ready to learn about manipulating text data using Python's powerful string methods and operations.

---

# Section 4: String Manipulation and Methods

## Introduction

Strings are one of the most commonly used data types in programming. Whether you're processing user input, formatting output, or working with text files, you'll frequently need to manipulate strings. Python provides dozens of built-in methods that make text processing powerful and intuitive.

## Core Concepts

**String Indexing**: Every character in a string has a position called an index. Python uses zero-based indexing, meaning the first character is at position 0, the second at position 1, and so on. You can also use negative indices to count from the end: -1 is the last character, -2 is the second-to-last, etc.

**String Slicing**: You can extract portions of a string using slice notation `string[start:end]`. The slice includes the character at the start position but excludes the character at the end position. This lets you grab substrings from any part of your text.

**Immutability**: Strings in Python are immutable, meaning you cannot change individual characters. When you "modify" a string, Python actually creates a new string. This is important to understand when working with string methods.

**String Methods**: Python strings come with many built-in methods that return new strings with modifications applied. These methods don't change the original string—they create and return a new one. Common categories include case conversion, searching, splitting, and cleaning.

**String Concatenation**: You can combine strings using the `+` operator, though f-strings are usually more readable for complex formatting. The `*` operator repeats strings a specified number of times.

**Escape Characters**: Special characters like newlines (`\n`), tabs (`\t`), and quotes (`\"`) can be included in strings using backslash notation.

## Code Examples

**String Indexing and Slicing**:
```python
text = "Python Programming"

# Indexing individual characters
print(text[0])      # P (first character)
print(text[7])      # P (eighth character - the P in Programming)
print(text[-1])     # g (last character)
print(text[-4])     # m (fourth from end)

# Slicing substrings
print(text[0:6])    # Python (characters 0 through 5)
print(text[7:])     # Programming (character 7 to the end)
print(text[:6])     # Python (beginning to character 5)
print(text[7:11])   # Prog (characters 7 through 10)

# Advanced slicing with step
print(text[::2])    # Pto rgamn (every other character)
print(text[::-1])   # gnimmargorP nohtyP (reverse the string)
```

**Case Conversion Methods**:
```python
name = "alice SMITH"

# Case conversion
print(name.upper())      # ALICE SMITH
print(name.lower())      # alice smith
print(name.title())      # Alice Smith
print(name.capitalize()) # Alice smith
print(name.swapcase())   # ALICE smith

# Checking case
print("HELLO".isupper())    # True
print("hello".islower())    # True
print("Hello".istitle())    # True
print("Hello123".isalnum()) # True (alphanumeric)
```

**String Cleaning and Formatting**:
```python
messy_input = "  Hello, World!  \n"

# Cleaning whitespace
print(repr(messy_input.strip()))      # 'Hello, World!'
print(repr(messy_input.lstrip()))     # 'Hello, World!  \n'
print(repr(messy_input.rstrip()))     # '  Hello, World!'

# Replacing text
sentence = "I like cats and cats like me"
print(sentence.replace("cats", "dogs"))        # Replace all occurrences
print(sentence.replace("cats", "dogs", 1))     # Replace only first occurrence

# Padding and centering
word = "Python"
print(word.center(20, "-"))    # -------Python-------
print(word.ljust(10, "."))     # Python....
print(word.rjust(10, "."))     # ....Python
```

**String Searching and Splitting**:
```python
email = "user@example.com"
sentence = "Python is powerful and Python is fun"

# Finding substrings
print(email.find("@"))              # 4 (index where @ is found)
print(email.find("xyz"))            # -1 (not found)
print(sentence.count("Python"))     # 2 (appears twice)

# Checking string contents
print("@" in email)                 # True
print(email.startswith("user"))     # True
print(email.endswith(".com"))       # True

# Splitting strings
words = "apple,banana,cherry".split(",")
print(words)  # ['apple', 'banana', 'cherry']

lines = "First line\nSecond line\nThird line".split("\n")
print(lines)  # ['First line', 'Second line', 'Third line']

# Joining strings
fruits = ["apple", "banana", "cherry"]
print(", ".join(fruits))  # apple, banana, cherry
print(" | ".join(fruits)) # apple | banana | cherry
```

**Advanced String Operations**:
```python
# Working with user input
user_input = input("Enter your full name: ").strip().title()
print(f"Hello, {user_input}!")

# Processing text data
data = "John,25,Engineer,New York"
fields = data.split(",")
name, age, job, city = fields
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Job: {job}")
print(f"City: {city}")

# Creating formatted output
template = "Dear {name}, your account balance is ${amount:.2f}"
message = template.format(name="Alice", amount=1234.56)
print(message)

# Using escape characters
quote = "She said, \"Python is amazing!\""
multiline = "Line 1\nLine 2\nLine 3"
path = "C:\\Users\\Documents\\file.txt"  # Windows path with backslashes
print(quote)
print(multiline)
print(path)
```

## Common Mistakes

**Trying to Modify Strings Directly**: Writing `text[0] = "p"` to change the first character causes a TypeError. Strings are immutable—create a new string instead.

**Forgetting Return Values**: String methods return new strings. Writing `name.upper()` without assigning or printing the result doesn't change anything visible.

**Index Out of Range**: Accessing `text[100]` when the string only has 10 characters causes an IndexError. Always check string length or use safe slicing.

**Case Sensitivity in Searches**: Searching for "python" in "Python Programming" with `find()` returns -1. Use `.lower()` on both strings for case-insensitive searches.

## Practice Challenge

Create a program that asks users for their full name and email address. Clean the input by stripping whitespace and converting the name to title case. Check if the email contains "@" and ends with ".com" or ".org". Display a formatted message with the cleaned name and whether the email appears valid. Also, show the user's initials by extracting the first character of each name part.

## Moving Forward

Now that you can manipulate text effectively, let's learn about the operators that let you perform calculations and make comparisons in your programs.

---

# Section 5: Basic Operators

## Introduction

Operators are symbols that perform operations on values and variables. They're the building blocks for calculations, comparisons, and logical decisions in your programs. Understanding operators is essential for writing programs that can process data, make decisions, and solve problems.

## Core Concepts

**Arithmetic Operators**: These perform mathematical operations. Python includes the standard operators plus some special ones like floor division and exponentiation. The order of operations (PEMDAS) applies: parentheses, exponents, multiplication/division, addition/subtraction.

**Comparison Operators**: These compare two values and return True or False. They're essential for making decisions in your programs. You can compare numbers, strings (alphabetically), and other data types.

**Logical Operators**: The words `and`, `or`, and `not` combine or modify boolean values. They're crucial for creating complex conditions and decision-making logic.

**Assignment Operators**: Beyond the basic `=`, Python provides compound assignment operators that perform an operation and assignment in one step. These make code more concise and readable.

**Operator Precedence**: When multiple operators appear in an expression, Python follows specific rules about which operations to perform first. Understanding precedence helps you write correct expressions and avoid unexpected results.

## Code Examples

**Arithmetic Operators**:
```python
a = 10
b = 3

# Basic arithmetic
print(a + b)    # 13 (addition)
print(a - b)    # 7 (subtraction)
print(a * b)    # 30 (multiplication)
print(a / b)    # 3.3333... (division - always returns float)

# Special division operators
print(a // b)   # 3 (floor division - removes decimal part)
print(a % b)    # 1 (modulus - remainder after division)

# Exponentiation
print(a ** b)   # 1000 (10 to the power of 3)
print(25 ** 0.5) # 5.0 (square root using fractional exponent)

# Order of operations
result = 2 + 3 * 4      # 14, not 20 (multiplication first)
result2 = (2 + 3) * 4   # 20 (parentheses first)
print(result, result2)
```

**Comparison Operators**:
```python
x = 15
y = 20

# Numerical comparisons
print(x == y)   # False (equal to)
print(x != y)   # True (not equal to)
print(x < y)    # True (less than)
print(x > y)    # False (greater than)
print(x <= y)   # True (less than or equal to)
print(x >= y)   # False (greater than or equal to)

# String comparisons (alphabetical order)
name1 = "Alice"
name2 = "Bob"
print(name1 < name2)    # True (Alice comes before Bob)
print("apple" > "Zebra") # True (lowercase letters come after uppercase)

# Comparing different types can be tricky
print(5 == "5")     # False (integer vs string)
print(5 == 5.0)     # True (integer vs float with same value)
```

**Logical Operators**:
```python
age = 25
has_license = True
has_car = False

# AND operator - both conditions must be True
can_drive_legally = age >= 18 and has_license
print(can_drive_legally)  # True

# OR operator - at least one condition must be True
can_get_to_work = has_car or age >= 16
print(can_get_to_work)    # True

# NOT operator - reverses the boolean value
is_minor = not (age >= 18)
print(is_minor)           # False

# Complex logical expressions
can_rent_car = age >= 21 and has_license and not has_car
is_eligible = (age >= 18 or has_license) and age < 65
print(can_rent_car)       # False
print(is_eligible)        # True
```

**Assignment Operators**:
```python
# Basic assignment
score = 100

# Compound assignment operators
score += 10     # Same as: score = score + 10
print(score)    # 110

score -= 5      # Same as: score = score - 5
print(score)    # 105

score *= 2      # Same as: score = score * 2
print(score)    # 210

score //= 3     # Same as: score = score // 3
print(score)    # 70

# Works with strings too
greeting = "Hello"
greeting += " World"    # Same as: greeting = greeting + " World"
print(greeting)         # Hello World

# Multiple assignment
a, b, c = 1, 2, 3
print(a, b, c)          # 1 2 3
```

**Practical Applications**:
```python
# Calculate compound interest
principal = 1000
rate = 0.05  # 5% annual interest
years = 3

final_amount = principal * (1 + rate) ** years
interest_earned = final_amount - principal

print(f"Initial amount: ${principal}")
print(f"After {years} years: ${final_amount:.2f}")
print(f"Interest earned: ${interest_earned:.2f}")

# Grade calculator
test1 = 85
test2 = 92
test3 = 78
homework = 88

# Weighted average: tests 70%, homework 30%
final_grade = (test1 + test2 + test3) / 3 * 0.7 + homework * 0.3
passed = final_grade >= 70
honor_roll = final_grade >= 90

print(f"Final grade: {final_grade:.1f}")
print(f"Passed: {passed}")
print(f"Honor roll: {honor_roll}")
```

## Common Mistakes

**Using = Instead of ==**: Writing `if age = 18:` instead of `if age == 18:` causes a SyntaxError. Use `=` for assignment, `==` for comparison.

**Integer vs Float Division**: In Python 3, `/` always returns a float. If you want integer division, use `//`. Be aware that `10 / 2` gives `5.0`, not `5`.

**Logical Operator Precedence**: `not` has higher precedence than `and` and `or`. The expression `not x == y` is equivalent to `(not x) == y`, which is usually not what you want. Use parentheses: `not (x == y)`.

**Comparing Different Types**: Comparing strings and numbers can give unexpected results or errors. Always ensure you're comparing compatible types.

## Practice Challenge

Create a program that calculates the cost of a pizza order. Ask for the pizza size (small=10, medium=15, large=20), number of toppings ($2 each), and whether they want delivery ($3 fee). Calculate the subtotal, tax (8%), and total. Also determine if they qualify for a discount (orders over $25 get 10% off). Display all the calculations and whether they got the discount.

## Moving Forward

With operators mastered, you can now learn about conditional statements—the programming structures that let your programs make decisions and execute different code based on conditions.

---

# Section 6: Conditional Statements

## Introduction

Conditional statements are the decision-making structures in programming. They allow your program to execute different code based on whether certain conditions are true or false. This is fundamental to creating programs that respond intelligently to different situations and user inputs.

## Core Concepts

**The if Statement**: The basic conditional structure. It executes a block of code only if a specified condition is true. The condition can be any expression that evaluates to True or False.

**The elif Statement**: Short for "else if," this allows you to check multiple conditions in sequence. If the first condition is false, Python checks the elif condition. You can have multiple elif statements in a single conditional structure.

**The else Statement**: This provides a default action when none of the previous conditions are true. It's optional but useful for handling all other cases not explicitly covered by if and elif statements.

**Boolean Context**: Python considers certain values as "falsy" (like 0, empty strings, empty lists) and others as "truthy" (like non-zero numbers, non-empty strings). This lets you use values directly in conditions without explicit comparisons.

**Nested Conditions**: You can place conditional statements inside other conditional statements. This creates more complex decision trees but should be used judiciously to maintain code readability.

**Conditional Expressions**: Python supports a compact way to write simple conditions using the format `value_if_true if condition else value_if_false`.

## Code Examples

**Basic if, elif, else Structure**:
```python
# Simple age-based program access
age = int(input("Enter your age: "))

if age < 13:
    print("You're a child. Welcome to the kids' section!")
    access_level = "basic"
elif age < 18:
    print("You're a teenager. You have teen access!")
    access_level = "teen"
elif age < 65:
    print("You're an adult. Full access granted!")
    access_level = "full"
else:
    print("You're a senior. Senior discount applied!")
    access_level = "senior"

print(f"Your access level is: {access_level}")
```

**Multiple Conditions with Logical Operators**:
```python
# Weather-based activity suggester
temperature = float(input("What's the temperature (F)? "))
is_raining = input("Is it raining? (yes/no): ").lower() == "yes"
is_windy = input("Is it windy? (yes/no): ").lower() == "yes"

if temperature >= 75 and not is_raining and not is_windy:
    print("Perfect day for outdoor activities!")
    suggestion = "Go hiking or have a picnic"
elif temperature >= 60 and not is_raining:
    print("Nice day with jacket weather")
    suggestion = "Take a walk in the park"
elif is_raining and temperature >= 50:
    print("Rainy but not too cold")
    suggestion = "Visit a museum or read indoors"
elif temperature < 32:
    print("It's freezing!")
    suggestion = "Stay warm inside with hot cocoa"
else:
    print("Weather is challenging today")
    suggestion = "Indoor activities recommended"

print(f"Suggestion: {suggestion}")
```

**Using Boolean Context**:
```python
# User input validation
username = input("Enter a username: ").strip()
password = input("Enter a password: ").strip()

# Empty strings are "falsy" in Python
if not username:  # Same as: if username == ""
    print("Username cannot be empty!")
elif len(username) < 3:
    print("Username must be at least 3 characters long!")
elif not password:
    print("Password cannot be empty!")
elif len(password) < 6:
    print("Password must be at least 6 characters long!")
else:
    print("Account created successfully!")
    print(f"Welcome, {username}!")
```

**Nested Conditionals**:
```python
# Grade calculator with multiple criteria
score = float(input("Enter your test score: "))

if score >= 0 and score <= 100:  # Valid score range
    if score >= 90:
        letter_grade = "A"
        if score >= 97:
            print("Outstanding! A+")
        else:
            print("Excellent work! A")
    elif score >= 80:
        letter_grade = "B"
        print("Good job! B")
    elif score >= 70:
        letter_grade = "C"
        print("Satisfactory. C")
    elif score >= 60:
        letter_grade = "D"
        print("Needs improvement. D")
    else:
        letter_grade = "F"
        print("Please see me after class. F")

    # Additional feedback based on grade
    if letter_grade in ["A", "B"]:
        print("Great work! Keep it up!")
    elif letter_grade == "C":
        print("You're doing okay, but there's room for improvement.")
    else:
        print("Let's work together to improve your understanding.")

else:
    print("Invalid score! Please enter a number between 0 and 100.")
```

**Conditional Expressions (Ternary Operator)**:
```python
# Simple examples of conditional expressions
age = 20
status = "adult" if age >= 18 else "minor"
print(f"You are an {status}")

# Can be used in function calls and assignments
temperature = 85
clothing = "shorts" if temperature > 75 else "pants"
print(f"You should wear {clothing} today")

# Useful for default values
user_input = input("Enter your name (or press Enter): ")
name = user_input if user_input else "Anonymous"
print(f"Hello, {name}!")

# Can be chained, but use sparingly for readability
grade = 95
level = "excellent" if grade >= 90 else "good" if grade >= 80 else "needs work"
print(f"Your performance is {level}")
```

**Real-World Application - Simple ATM Logic**:
```python
# ATM withdrawal system
balance = 1000.00
pin = "1234"

entered_pin = input("Enter your PIN: ")

if entered_pin == pin:
    print(f"Current balance: ${balance:.2f}")

    amount = float(input("Enter withdrawal amount: $"))

    if amount <= 0:
        print("Invalid amount. Please enter a positive number.")
    elif amount > balance:
        print("Insufficient funds!")
        print(f"Your current balance is ${balance:.2f}")
    elif amount > 500:
        print("Daily withdrawal limit is $500.")
    else:
        new_balance = balance - amount
        print("Transaction successful!")
        print(f"You withdrew: ${amount:.2f}")
        print(f"New balance: ${new_balance:.2f}")

        # Additional service offer
        if new_balance < 100:
            print("Warning: Your balance is getting low.")

else:
    print("Incorrect PIN. Access denied.")
    print("Please contact your bank if you've forgotten your PIN.")
```

## Common Mistakes

**Using Assignment Instead of Comparison**: Writing `if age = 18:` instead of `if age == 18:` causes a SyntaxError. Remember that `=` assigns values, while `==` compares them.

**Forgetting Colons**: Python requires a colon `:` after every if, elif, and else statement. Forgetting it causes a SyntaxError.

**Incorrect Indentation**: All code inside a conditional block must be indented consistently. Python uses indentation to determine which code belongs to which condition.

**Unreachable Conditions**: Placing a broad condition before a more specific one can make the specific condition unreachable. For example, checking `age >= 0` before checking `age >= 18` means the second condition never gets tested.

## Practice Challenge

Create a simple restaurant ordering system. Ask the user what type of meal they want (breakfast, lunch, dinner), then based on their choice, show different menu options and prices. Calculate the total with tax (8%), and apply discounts: 10% for orders over $20, 15% for orders over $50. Handle invalid menu choices gracefully and show the final receipt.

## Moving Forward

Now that your programs can make decisions, let's learn about loops—the structures that let your programs repeat actions efficiently and handle repetitive tasks.

---

# Section 7: Loops

## Introduction

Loops are programming structures that repeat a block of code multiple times. Instead of writing the same code over and over, loops let you execute it repeatedly based on conditions or for a specific number of iterations. They're essential for processing data, handling user input, and automating repetitive tasks.

## Core Concepts

**The while Loop**: Repeats code as long as a condition remains true. It's useful when you don't know in advance how many times the loop should run. The condition is checked before each iteration, so if it's initially false, the loop never executes.

**The for Loop**: Repeats code for each item in a sequence (like a string, list, or range). It's perfect when you know how many times to repeat or when you want to process each element in a collection. Python's for loops are particularly powerful and readable.

**The range() Function**: Generates sequences of numbers, commonly used with for loops. It can create sequences with start, stop, and step values. Understanding range() is crucial for numeric loops.

**Loop Control Statements**: `break` exits a loop immediately, while `continue` skips the rest of the current iteration and moves to the next one. These give you fine control over loop execution.

**Nested Loops**: Loops inside other loops. The inner loop completes all its iterations for each iteration of the outer loop. They're useful for processing multi-dimensional data but can impact performance.

**Loop Patterns**: Common ways to use loops include counting, accumulating values, searching through data, and validating user input. Recognizing these patterns helps you choose the right loop structure.

**Infinite Loops**: Loops that never end, usually due to conditions that never become false. While sometimes intentional, they're often bugs that can crash your program.

## Code Examples

**Basic while Loop Patterns**:
```python
# Counting with while loop
count = 1
while count <= 5:
    print(f"Count: {count}")
    count += 1  # This is crucial - without it, infinite loop!

print("Loop finished!")

# User input validation with while loop
password = ""
while len(password) < 8:
    password = input("Enter a password (at least 8 characters): ")
    if len(password) < 8:
        print(f"Too short! You need {8 - len(password)} more characters.")

print("Password accepted!")

# Accumulator pattern - sum of numbers
total = 0
number = 1
while number <= 100:
    total += number
    number += 1

print(f"Sum of numbers 1 to 100: {total}")
```

**for Loops with range()**:
```python
# Basic counting
for i in range(5):  # 0, 1, 2, 3, 4
    print(f"Iteration {i}")

# Counting with custom start and stop
for i in range(1, 6):  # 1, 2, 3, 4, 5
    print(f"Number: {i}")

# Counting with step
for i in range(0, 11, 2):  # 0, 2, 4, 6, 8, 10
    print(f"Even number: {i}")

# Counting backwards
for i in range(10, 0, -1):  # 10, 9, 8, 7, 6, 5, 4, 3, 2, 1
    print(f"Countdown: {i}")

print("Blast off!")

# Practical example - multiplication table
number = int(input("Enter a number for its multiplication table: "))
for i in range(1, 11):
    result = number * i
    print(f"{number} × {i} = {result}")
```

**for Loops with Strings and Collections**:
```python
# Iterating through characters in a string
name = "Python"
for letter in name:
    print(f"Letter: {letter}")

# Processing user input
sentence = input("Enter a sentence: ")
vowel_count = 0
for char in sentence.lower():
    if char in "aeiou":
        vowel_count += 1

print(f"Number of vowels: {vowel_count}")

# Working with lists (we'll cover lists more in Section 8)
colors = ["red", "green", "blue", "yellow"]
for color in colors:
    print(f"I like the color {color}")

# Enumerate for index and value
for index, color in enumerate(colors):
    print(f"Color {index + 1}: {color}")
```

**Loop Control with break and continue**:
```python
# Using break to exit early
print("Finding the first number divisible by 7:")
for num in range(1, 50):
    if num % 7 == 0:
        print(f"Found it: {num}")
        break  # Exit the loop immediately
else:
    print("No number found")  # This runs if break was never called

# Using continue to skip iterations
print("\nOdd numbers from 1 to 10:")
for num in range(1, 11):
    if num % 2 == 0:  # If number is even
        continue  # Skip the rest of this iteration
    print(num)

# Practical example - input validation with break
while True:  # Infinite loop
    age = input("Enter your age (or 'quit' to exit): ")

    if age.lower() == 'quit':
        print("Goodbye!")
        break

    if not age.isdigit():
        print("Please enter a valid number.")
        continue

    age = int(age)
    if age < 0 or age > 150:
        print("Please enter a realistic age.")
        continue

    # If we get here, age is valid
    print(f"You are {age} years old.")
    break
```

**Nested Loops**:
```python
# Creating a multiplication table
print("Multiplication Table (1-5):")
print("   ", end="")
for j in range(1, 6):
    print(f"{j:4}", end="")
print()  # New line

for i in range(1, 6):
    print(f"{i}: ", end="")
    for j in range(1, 6):
        product = i * j
        print(f"{product:4}", end="")
    print()  # New line after each row

# Pattern printing
print("\nTriangle pattern:")
for row in range(1, 6):
    for col in range(row):
        print("*", end=" ")
    print()  # New line after each row

# Finding all pairs
numbers = [1, 2, 3, 4]
print("\nAll number pairs:")
for first in numbers:
    for second in numbers:
        if first != second:  # Don't pair a number with itself
            print(f"({first}, {second})")
```

**Advanced Loop Applications**:
```python
# Simple guessing game
import random

secret_number = random.randint(1, 100)
max_attempts = 7
attempts = 0

print("I'm thinking of a number between 1 and 100!")
print(f"You have {max_attempts} attempts to guess it.")

while attempts < max_attempts:
    attempts += 1

    try:
        guess = int(input(f"Attempt {attempts}: Enter your guess: "))
    except ValueError:
        print("Please enter a valid number!")
        attempts -= 1  # Don't count invalid input as an attempt
        continue

    if guess == secret_number:
        print(f"Congratulations! You guessed it in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    remaining = max_attempts - attempts
    if remaining > 0:
        print(f"You have {remaining} attempts left.")

else:  # This runs if the while loop completes without break
    print(f"Game over! The number was {secret_number}")

# Data processing example
print("\n--- Grade Statistics ---")
grades = []
total_students = int(input("How many students? "))

# Collect grades
for i in range(total_students):
    while True:
        try:
            grade = float(input(f"Enter grade for student {i+1}: "))
            if 0 <= grade <= 100:
                grades.append(grade)
                break
            else:
                print("Grade must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

# Calculate statistics
if grades:
    total = sum(grades)
    average = total / len(grades)
    highest = max(grades)
    lowest = min(grades)

    # Count letter grades
    a_count = sum(1 for grade in grades if grade >= 90)
    b_count = sum(1 for grade in grades if 80 <= grade < 90)
    c_count = sum(1 for grade in grades if 70 <= grade < 80)
    d_count = sum(1 for grade in grades if 60 <= grade < 70)
    f_count = sum(1 for grade in grades if grade < 60)

    print(f"\nClass Statistics:")
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")
    print(f"Grade Distribution:")
    print(f"  A's: {a_count}")
    print(f"  B's: {b_count}")
    print(f"  C's: {c_count}")
    print(f"  D's: {d_count}")
    print(f"  F's: {f_count}")
```

## Common Mistakes

**Infinite Loops**: Forgetting to modify the loop condition variable inside a while loop. Always ensure the condition can eventually become false.

**Off-by-One Errors**: Looping one too many or one too few times. Remember that `range(5)` goes from 0 to 4, not 1 to 5.

**Modifying Loop Variables**: Changing the loop variable inside a for loop can lead to unexpected behavior. It's generally better to use the loop variable as read-only.

**Nested Loop Confusion**: Losing track of which loop level you're in, especially with break and continue statements. These only affect the innermost loop they're in.

**Using break/continue Outside Loops**: These statements only work inside loops. Using them elsewhere causes a SyntaxError.

## Practice Challenge

Create a number analysis program that asks users to enter numbers one at a time (they can enter 'done' to finish). For each number, validate that it's actually a number. Once they're done, calculate and display: the count of numbers entered, their sum, average, the largest and smallest numbers, and how many were positive, negative, and zero. Use appropriate loops and include proper input validation.

## Moving Forward

With loops mastered, you can now handle repetitive tasks efficiently. Next, we'll explore lists—Python's most versatile data structure for storing and manipulating collections of data.

---

# Section 8: Lists and List Methods

## Introduction

Lists are Python's most fundamental data structure for storing collections of items. Unlike variables that hold single values, lists can contain multiple items of any data type—numbers, strings, booleans, or even other lists. Lists are ordered, changeable, and allow duplicate values, making them incredibly versatile for data manipulation and storage.

## Core Concepts

**List Creation and Structure**: Lists are created using square brackets `[]` with items separated by commas. They maintain the order of elements and allow you to access items by their position (index). Lists can be empty, contain one item, or hold thousands of elements.

**Zero-Based Indexing**: Like strings, lists use zero-based indexing. The first item is at index 0, the second at index 1, and so on. You can also use negative indices to count from the end: -1 is the last item, -2 is the second-to-last.

**Mutability**: Unlike strings, lists are mutable—you can change, add, or remove items after creation. This makes lists perfect for situations where your data needs to grow, shrink, or change over time.

**List Methods**: Python provides many built-in methods for list manipulation. These methods either modify the list in-place (changing the original list) or return new values. Understanding the difference is crucial for avoiding bugs.

**List Slicing**: You can extract portions of lists using slice notation, just like with strings. This creates new lists containing the selected elements without modifying the original list.

**List Comprehensions**: A powerful, concise way to create new lists by applying expressions to each item in an existing sequence. They're more readable and often faster than equivalent for loops.

## Code Examples

**Creating and Accessing Lists**:
```python
# Different ways to create lists
numbers = [1, 2, 3, 4, 5]
names = ["Alice", "Bob", "Charlie"]
mixed = [1, "hello", 3.14, True]
empty = []

# Accessing elements by index
print(numbers[0])    # 1 (first element)
print(names[-1])     # Charlie (last element)
print(mixed[2])      # 3.14

# Slicing lists
print(numbers[1:4])  # [2, 3, 4] (elements 1, 2, 3)
print(names[:2])     # ['Alice', 'Bob'] (first two elements)
print(numbers[::2])  # [1, 3, 5] (every other element)

# List length and membership
print(len(numbers))        # 5
print("Bob" in names)      # True
print("David" not in names) # True
```

**Modifying Lists**:
```python
# Changing individual elements
fruits = ["apple", "banana", "orange"]
fruits[1] = "grape"  # Replace banana with grape
print(fruits)        # ['apple', 'grape', 'orange']

# Adding elements
fruits.append("kiwi")           # Add to end: ['apple', 'grape', 'orange', 'kiwi']
fruits.insert(1, "mango")       # Insert at position 1
print(fruits)                   # ['apple', 'mango', 'grape', 'orange', 'kiwi']

# Removing elements
fruits.remove("grape")          # Remove first occurrence of 'grape'
last_fruit = fruits.pop()       # Remove and return last element ('kiwi')
second_fruit = fruits.pop(1)    # Remove and return element at index 1 ('mango')
print(fruits)                   # ['apple', 'orange']
print(f"Removed: {last_fruit}, {second_fruit}")

# Extending lists
more_fruits = ["strawberry", "blueberry"]
fruits.extend(more_fruits)      # Add all elements from another list
print(fruits)                   # ['apple', 'orange', 'strawberry', 'blueberry']
```

**List Methods and Operations**:
```python
# Working with numbers
scores = [85, 92, 78, 96, 88, 92]

# Sorting and organizing
scores.sort()                   # Sort in-place (modifies original)
print(scores)                   # [78, 85, 88, 92, 92, 96]

scores.sort(reverse=True)       # Sort descending
print(scores)                   # [96, 92, 92, 88, 85, 78]

# Counting and finding
print(scores.count(92))         # 2 (how many times 92 appears)
print(scores.index(88))         # 3 (first index where 88 is found)

# Reversing
scores.reverse()                # Reverse the order in-place
print(scores)                   # [78, 85, 88, 92, 92, 96]

# Copying lists (important concept!)
original = [1, 2, 3]
copy1 = original.copy()         # Creates a new list
copy2 = original[:]             # Another way to copy
copy3 = list(original)          # Yet another way

original.append(4)
print(original)                 # [1, 2, 3, 4]
print(copy1)                    # [1, 2, 3] (unchanged)
```

**Nested Lists and 2D Data**:
```python
# Lists can contain other lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Accessing nested elements
print(matrix[0])        # [1, 2, 3] (first row)
print(matrix[1][2])     # 6 (row 1, column 2)

# Student grades example
students = [
    ["Alice", 85, 92, 78],
    ["Bob", 90, 88, 94],
    ["Charlie", 78, 85, 82]
]

# Processing nested data
for student in students:
    name = student[0]
    grades = student[1:]  # All elements except the first (name)
    average = sum(grades) / len(grades)
    print(f"{name}: Average = {average:.1f}")
```

**List Comprehensions**:
```python
# Traditional approach with loop
numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num ** 2)
print(squares)  # [1, 4, 9, 16, 25]

# List comprehension (more Pythonic)
squares = [num ** 2 for num in numbers]
print(squares)  # [1, 4, 9, 16, 25]

# More complex examples
words = ["hello", "world", "python", "programming"]
lengths = [len(word) for word in words]
print(lengths)  # [5, 5, 6, 11]

# With conditions
even_squares = [num ** 2 for num in range(10) if num % 2 == 0]
print(even_squares)  # [0, 4, 16, 36, 64]

# Processing strings
sentence = "Python is awesome"
vowels = [char for char in sentence.lower() if char in "aeiou"]
print(vowels)  # ['y', 'o', 'i', 'a', 'e', 'o', 'e']
```

**Real-World Application - Shopping Cart**:
```python
# Shopping cart management system
cart = []
prices = {"apple": 0.50, "banana": 0.30, "orange": 0.60, "bread": 2.50, "milk": 3.20}

print("Welcome to the Store!")
print("Available items:", ", ".join(prices.keys()))

while True:
    action = input("\nWhat would you like to do? (add/remove/view/checkout/quit): ").lower()

    if action == "quit":
        break
    elif action == "add":
        item = input("Enter item name: ").lower()
        if item in prices:
            cart.append(item)
            print(f"{item.title()} added to cart!")
        else:
            print("Item not available.")
    elif action == "remove":
        if not cart:
            print("Cart is empty!")
        else:
            print("Items in cart:", cart)
            item = input("Enter item to remove: ").lower()
            if item in cart:
                cart.remove(item)
                print(f"{item.title()} removed from cart!")
            else:
                print("Item not in cart.")
    elif action == "view":
        if not cart:
            print("Cart is empty!")
        else:
            print("\nYour cart:")
            item_counts = {}
            for item in cart:
                item_counts[item] = item_counts.get(item, 0) + 1

            total = 0
            for item, count in item_counts.items():
                cost = prices[item] * count
                total += cost
                print(f"  {item.title()}: {count} × ${prices[item]:.2f} = ${cost:.2f}")
            print(f"Total: ${total:.2f}")
    elif action == "checkout":
        if not cart:
            print("Cart is empty!")
        else:
            total = sum(prices[item] for item in cart)
            tax = total * 0.08
            final_total = total + tax
            print(f"\nFinal Receipt:")
            print(f"Subtotal: ${total:.2f}")
            print(f"Tax (8%): ${tax:.2f}")
            print(f"Total: ${final_total:.2f}")
            print("Thank you for your purchase!")
            cart.clear()
    else:
        print("Invalid action. Try: add, remove, view, checkout, or quit")
```

## Common Mistakes

**Index Out of Range**: Trying to access `my_list[5]` when the list only has 3 elements causes an IndexError. Always check list length or use safe methods.

**Modifying Lists While Iterating**: Changing a list's size during iteration can cause unexpected behavior. If you need to modify, iterate over a copy: `for item in my_list.copy():`.

**Confusing Methods That Modify vs. Return**: Methods like `append()` and `sort()` modify the list in-place and return None. Don't write `my_list = my_list.append(item)` as this sets my_list to None.

**Shallow vs. Deep Copying**: When lists contain other lists, copying only creates a shallow copy. Changes to nested lists affect both the original and copy. Use the `copy` module's `deepcopy()` for truly independent copies.

**List Reference Issues**: Writing `list2 = list1` creates two names pointing to the same list. Changes to one affect the other. Use `list2 = list1.copy()` to create an independent copy.

## Practice Challenge

Create a student gradebook program. Start with an empty list and let users add student records (each record contains name and three test scores). Provide options to: add a new student, display all students with their averages, find the student with the highest average, remove a student, and display class statistics (overall average, highest/lowest individual scores). Use lists and list methods throughout.

## Moving Forward

Lists provide excellent data storage, but to organize and reuse code effectively, you need functions—reusable blocks of code that make your programs cleaner and more maintainable.

---

# Section 9: Functions

## Introduction

Functions are reusable blocks of code that perform specific tasks. They're fundamental to writing clean, organized, and maintainable programs. Instead of repeating the same code multiple times, you write it once in a function and call it whenever needed. Functions also make complex problems more manageable by breaking them into smaller, focused pieces.

## Core Concepts

**Function Definition**: Functions are defined using the `def` keyword, followed by a name, parentheses for parameters, and a colon. The function body is indented and contains the code to execute when the function is called.

**Parameters and Arguments**: Parameters are variables listed in the function definition that receive values when the function is called. Arguments are the actual values passed to the function. Understanding the difference helps you write flexible, reusable functions.

**Return Values**: Functions can return values using the `return` statement. This allows functions to process data and provide results back to the calling code. Functions without explicit return statements return `None`.

**Local vs. Global Scope**: Variables created inside functions are local—they only exist within that function. Variables created outside functions are global—they can be accessed from anywhere in the program. Understanding scope prevents common bugs.

**Default Parameters**: You can provide default values for parameters, making them optional when calling the function. This creates more flexible functions that work in various situations.

**Variable-Length Arguments**: Functions can accept varying numbers of arguments using `*args` (for positional arguments) and `**kwargs` (for keyword arguments). This creates very flexible functions.

**Lambda Functions**: Short, anonymous functions defined inline using the `lambda` keyword. They're useful for simple operations that don't warrant full function definitions.

## Code Examples

**Basic Function Definition and Calling**:
```python
# Simple function with no parameters
def greet():
    print("Hello, World!")
    print("Welcome to Python functions!")

# Call the function
greet()  # Prints both messages

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")
    print("Nice to meet you!")

# Call with argument
greet_person("Alice")  # Hello, Alice!
greet_person("Bob")    # Hello, Bob!

# Function with multiple parameters
def calculate_area(length, width):
    area = length * width
    print(f"The area of a {length}×{width} rectangle is {area}")

calculate_area(5, 3)   # The area of a 5×3 rectangle is 15
calculate_area(10, 7)  # The area of a 10×7 rectangle is 70
```

**Functions with Return Values**:
```python
# Function that returns a value
def add_numbers(a, b):
    result = a + b
    return result  # Send the result back to caller

# Use the returned value
sum1 = add_numbers(5, 3)
sum2 = add_numbers(10, 20)
print(f"First sum: {sum1}, Second sum: {sum2}")

# Function with multiple calculations
def rectangle_info(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter  # Return multiple values as a tuple

# Unpack the returned values
area, perimeter = rectangle_info(5, 3)
print(f"Area: {area}, Perimeter: {perimeter}")

# Function with conditional returns
def get_grade_letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Use in a loop
scores = [95, 87, 76, 64, 52]
for score in scores:
    letter = get_grade_letter(score)
    print(f"Score {score}: Grade {letter}")
```

**Default Parameters and Flexible Functions**:
```python
# Function with default parameters
def introduce_person(name, age=25, city="Unknown"):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")
    print("-" * 20)

# Call with different numbers of arguments
introduce_person("Alice")                    # Uses defaults for age and city
introduce_person("Bob", 30)                  # Uses default for city only
introduce_person("Charlie", 28, "New York")  # All parameters provided

# Keyword arguments (can be in any order)
introduce_person(city="Boston", name="David", age=35)

# Function for calculating compound interest
def compound_interest(principal, rate, time=1, compounds_per_year=1):
    amount = principal * (1 + rate/compounds_per_year) ** (compounds_per_year * time)
    interest = amount - principal
    return amount, interest

# Different ways to call it
final1, earned1 = compound_interest(1000, 0.05)  # 1 year, annually
final2, earned2 = compound_interest(1000, 0.05, 3)  # 3 years, annually
final3, earned3 = compound_interest(1000, 0.05, 3, 12)  # 3 years, monthly

print(f"1 year: ${final1:.2f} (earned ${earned1:.2f})")
print(f"3 years: ${final2:.2f} (earned ${earned2:.2f})")
print(f"3 years monthly: ${final3:.2f} (earned ${earned3:.2f})")
```

**Local vs. Global Scope**:
```python
# Global variable
total_score = 0
game_count = 0

def add_game_score(score):
    global total_score, game_count  # Declare we want to modify global variables
    total_score += score
    game_count += 1
    print(f"Game {game_count}: Score {score}, Total: {total_score}")

def get_average():
    if game_count > 0:
        return total_score / game_count
    return 0

# Using the functions
add_game_score(85)
add_game_score(92)
add_game_score(78)

average = get_average()
print(f"Average score: {average:.1f}")

# Better approach - avoid global variables when possible
def calculate_statistics(scores):
    if not scores:
        return 0, 0, 0, 0

    total = sum(scores)
    average = total / len(scores)
    highest = max(scores)
    lowest = min(scores)

    return total, average, highest, lowest

# Usage
game_scores = [85, 92, 78, 96, 88]
total, avg, high, low = calculate_statistics(game_scores)
print(f"Total: {total}, Average: {avg:.1f}, High: {high}, Low: {low}")
```

**Advanced Function Features**:
```python
# Variable-length arguments with *args
def calculate_sum(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Call with any number of arguments
print(calculate_sum(1, 2, 3))           # 6
print(calculate_sum(5, 10, 15, 20))     # 50
print(calculate_sum(100))               # 100

# Keyword arguments with **kwargs
def create_profile(name, **details):
    print(f"Profile for {name}:")
    for key, value in details.items():
        print(f"  {key.title()}: {value}")

create_profile("Alice", age=25, city="Boston", job="Engineer")
create_profile("Bob", age=30, hobby="Photography", pet="Dog")

# Lambda functions (anonymous functions)
# Traditional function
def square(x):
    return x ** 2

# Lambda equivalent
square_lambda = lambda x: x ** 2

# Using lambdas with built-in functions
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# Filtering with lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4]
```

**Real-World Application - Text Processing System**:
```python
def clean_text(text):
    """Remove extra whitespace and convert to lowercase."""
    return text.strip().lower()

def count_words(text):
    """Count the number of words in text."""
    words = text.split()
    return len(words)

def count_vowels(text):
    """Count vowels in text."""
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count

def analyze_text(text):
    """Comprehensive text analysis."""
    cleaned = clean_text(text)

    word_count = count_words(cleaned)
    char_count = len(cleaned)
    vowel_count = count_vowels(cleaned)
    consonant_count = sum(1 for char in cleaned if char.isalpha() and char not in "aeiou")

    # Calculate readability metrics
    avg_word_length = char_count / word_count if word_count > 0 else 0

    return {
        "word_count": word_count,
        "character_count": char_count,
        "vowel_count": vowel_count,
        "consonant_count": consonant_count,
        "average_word_length": avg_word_length
    }

def display_analysis(text):
    """Display comprehensive text analysis."""
    print(f"Analyzing: '{text[:50]}{'...' if len(text) > 50 else ''}'")
    print("=" * 50)

    stats = analyze_text(text)

    for key, value in stats.items():
        if key == "average_word_length":
            print(f"{key.replace('_', ' ').title()}: {value:.2f}")
        else:
            print(f"{key.replace('_', ' ').title()}: {value}")

# Interactive text analyzer
def text_analyzer():
    print("Welcome to the Text Analyzer!")

    while True:
        text = input("\nEnter text to analyze (or 'quit' to exit): ").strip()

        if text.lower() == 'quit':
            print("Thank you for using Text Analyzer!")
            break

        if not text:
            print("Please enter some text.")
            continue

        display_analysis(text)

# Uncomment to run interactively:
# text_analyzer()

# Example usage
sample_texts = [
    "Python is an amazing programming language!",
    "Functions make code reusable and organized.",
    "The quick brown fox jumps over the lazy dog."
]

for text in sample_texts:
    display_analysis(text)
    print()
```

## Common Mistakes

**Forgetting Return Statements**: If your function should produce a value, don't forget `return`. Functions without return statements return `None`, which might not be what you expect.

**Modifying Mutable Parameters**: When you pass a list to a function and modify it, you're changing the original list. If you don't want this behavior, work with a copy: `def process_list(items): items = items.copy()`.

**Mixing Local and Global Variables**: Using the same name for local and global variables can cause confusion. Be explicit with `global` keyword when you need to modify global variables.

**Calling Functions Without Parentheses**: Writing `greet` instead of `greet()` references the function object but doesn't call it. Always use parentheses to execute functions.

## Practice Challenge

Create a personal finance calculator with these functions: `calculate_monthly_payment(loan_amount, annual_rate, years)` for loan payments, `calculate_savings_goal(target_amount, monthly_deposit, annual_rate)` to find time needed to reach a savings goal, and `budget_analyzer(income, expenses_dict)` that calculates remaining money and suggests savings. Create a main menu system that lets users choose which calculator to use.

## Moving Forward

Functions help organize your code, but you also need efficient ways to organize your data. Let's explore dictionaries and tuples—data structures that let you store related information in organized, accessible ways.

---

# Section 10: Dictionaries and Tuples

## Introduction

While lists store ordered collections of items accessed by position, dictionaries store data as key-value pairs, allowing you to access information by meaningful names rather than numeric indices. Tuples, meanwhile, are immutable ordered collections perfect for storing related data that shouldn't change. Together, these data structures provide powerful ways to organize and access information in your programs.

## Core Concepts

**Dictionaries (dict)**: Unordered collections of key-value pairs where each key must be unique. Think of them like real dictionaries where you look up definitions (values) using words (keys). They're perfect for storing related information about entities like people, products, or settings.

**Dictionary Keys and Values**: Keys must be immutable types (strings, numbers, tuples) and must be unique within a dictionary. Values can be any data type—numbers, strings, lists, or even other dictionaries. This flexibility makes dictionaries incredibly versatile.

**Tuples**: Ordered, immutable collections of items. Once created, you cannot change a tuple's contents. They're ideal for storing coordinates, RGB color values, database records, or any group of related values that should stay together and unchanged.

**Dictionary Methods**: Python provides many methods for working with dictionaries, including getting keys, values, items, and safely accessing values that might not exist.

**Tuple Unpacking**: The ability to assign tuple values to multiple variables in one operation. This makes working with functions that return multiple values much cleaner and more readable.

**When to Use Each**: Use dictionaries when you need to associate data with meaningful names and need fast lookups. Use tuples when you have a fixed collection of related items that shouldn't change, especially when returning multiple values from functions.

## Code Examples

**Creating and Using Dictionaries**:
```python
# Different ways to create dictionaries
student = {
    "name": "Alice Johnson",
    "age": 20,
    "major": "Computer Science",
    "gpa": 3.85,
    "courses": ["Python", "Calculus", "Physics"]
}

# Another way to create dictionaries
inventory = dict(apples=50, bananas=30, oranges=25)

# Empty dictionary
settings = {}

# Accessing values
print(student["name"])          # Alice Johnson
print(student["courses"][0])    # Python (first course)

# Safe access with get() method
print(student.get("phone"))           # None (key doesn't exist)
print(student.get("phone", "N/A"))    # N/A (default value)

# Adding and modifying values
student["phone"] = "555-0123"     # Add new key-value pair
student["age"] = 21               # Modify existing value
student["courses"].append("Statistics")  # Modify list within dictionary

print(student)
```

**Dictionary Methods and Operations**:
```python
# Working with a product catalog
products = {
    "laptop": {"price": 999.99, "stock": 15, "category": "Electronics"},
    "book": {"price": 19.95, "stock": 50, "category": "Education"},
    "chair": {"price": 159.00, "stock": 8, "category": "Furniture"}
}

# Dictionary methods
print("Product names:", list(products.keys()))
print("All product data:", list(products.values()))
print("Key-value pairs:", list(products.items()))

# Iterating through dictionaries
print("\nProduct Catalog:")
for product_name, details in products.items():
    print(f"{product_name.title()}: ${details['price']:.2f} ({details['stock']} in stock)")

# Dictionary comprehensions
expensive_products = {name: info for name, info in products.items() if info["price"] > 100}
print("\nExpensive products:", list(expensive_products.keys()))

# Updating dictionaries
products["laptop"]["stock"] -= 2  # Sold 2 laptops
products.update({"tablet": {"price": 299.99, "stock": 20, "category": "Electronics"}})

# Removing items
removed_product = products.pop("chair")  # Remove and return value
print(f"\nRemoved: {removed_product}")
```

**Working with Tuples**:
```python
# Creating tuples
coordinates = (10, 20)          # 2D point
rgb_color = (255, 128, 0)       # Orange color
person_info = ("John", 25, "Engineer", True)  # Mixed data types

# Single item tuple (note the comma!)
single_item = (42,)             # Without comma, it's just parentheses around 42

# Tuple unpacking
x, y = coordinates
print(f"Point is at ({x}, {y})")

r, g, b = rgb_color
print(f"Color RGB: Red={r}, Green={g}, Blue={b}")

name, age, job, is_employed = person_info
print(f"{name} is a {age}-year-old {job}")

# Tuples are immutable - this would cause an error:
# coordinates[0] = 15  # TypeError!

# But you can reassign the entire tuple
coordinates = (15, 25)
print(f"New coordinates: {coordinates}")

# Tuples with lists (the tuple structure is immutable, but list contents can change)
student_record = ("Alice", [85, 90, 78])
student_record[1].append(92)  # This works - modifying the list inside
print(student_record)         # ('Alice', [85, 90, 78, 92])
```

**Combining Dictionaries and Tuples**:
```python
# Student gradebook using both data structures
class_roster = {
    "Alice": (85, 92, 78, 90),
    "Bob": (78, 85, 82, 88),
    "Charlie": (92, 95, 89, 94),
    "Diana": (88, 91, 86, 90)
}

def calculate_grade_stats(grades):
    """Calculate statistics for a tuple of grades."""
    if not grades:
        return (0, 0, 0)

    average = sum(grades) / len(grades)
    highest = max(grades)
    lowest = min(grades)
    return (average, highest, lowest)

def get_letter_grade(average):
    """Convert numeric average to letter grade."""
    if average >= 90: return "A"
    elif average >= 80: return "B"
    elif average >= 70: return "C"
    elif average >= 60: return "D"
    else: return "F"

# Process all students
print("Class Grade Report")
print("=" * 50)

for student_name, grades in class_roster.items():
    avg, high, low = calculate_grade_stats(grades)
    letter = get_letter_grade(avg)

    print(f"\n{student_name}:")
    print(f"  Grades: {grades}")
    print(f"  Average: {avg:.1f}")
    print(f"  Highest: {high}")
    print(f"  Lowest: {low}")
    print(f"  Letter Grade: {letter}")

# Class statistics
all_grades = []
for grades in class_roster.values():
    all_grades.extend(grades)

class_avg, class_high, class_low = calculate_grade_stats(tuple(all_grades))
print(f"\nClass Statistics:")
print(f"Class Average: {class_avg:.1f}")
print(f"Highest Score: {class_high}")
print(f"Lowest Score: {class_low}")
```

**Real-World Application - Contact Management System**:
```python
# Contact management using dictionaries and tuples
contacts = {}

def add_contact():
    """Add a new contact to the system."""
    name = input("Enter name: ").strip().title()
    if name in contacts:
        print(f"{name} already exists!")
        return

    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip().lower()
    address = input("Enter address: ").strip()

    # Store as tuple for immutability
    contact_info = (phone, email, address)
    contacts[name] = contact_info
    print(f"Added {name} to contacts!")

def display_contact(name):
    """Display contact information."""
    if name not in contacts:
        print(f"{name} not found in contacts.")
        return

    phone, email, address = contacts[name]
    print(f"\nContact: {name}")
    print(f"Phone: {phone}")
    print(f"Email: {email}")
    print(f"Address: {address}")

def search_contacts(query):
    """Search for contacts by name."""
    query = query.lower()
    matches = []

    for name in contacts.keys():
        if query in name.lower():
            matches.append(name)

    return matches

def list_all_contacts():
    """Display all contacts."""
    if not contacts:
        print("No contacts found.")
        return

    print(f"\nAll Contacts ({len(contacts)} total):")
    print("-" * 30)

    # Sort contacts by name
    for name in sorted(contacts.keys()):
        phone, email, address = contacts[name]
        print(f"{name}: {phone}")

def contact_manager():
    """Main contact management interface."""
    print("Contact Management System")

    # Sample data
    contacts.update({
        "Alice Johnson": ("555-0101", "alice@email.com", "123 Main St"),
        "Bob Smith": ("555-0102", "bob@email.com", "456 Oak Ave"),
        "Carol Brown": ("555-0103", "carol@email.com", "789 Pine Rd")
    })

    while True:
        print("\nOptions: add, search, display, list, quit")
        choice = input("Choose an action: ").lower().strip()

        if choice == "quit":
            print("Goodbye!")
            break
        elif choice == "add":
            add_contact()
        elif choice == "list":
            list_all_contacts()
        elif choice == "search":
            query = input("Enter search term: ").strip()
            if query:
                matches = search_contacts(query)
                if matches:
                    print(f"Found {len(matches)} match(es):")
                    for match in matches:
                        display_contact(match)
                else:
                    print("No matches found.")
        elif choice == "display":
            name = input("Enter name: ").strip().title()
            display_contact(name)
        else:
            print("Invalid choice. Please try again.")

# Uncomment to run:
# contact_manager()

# Example of using both data structures together
def create_student_report(students_dict):
    """Generate a comprehensive student report."""
    report = {
        "total_students": len(students_dict),
        "grade_distribution": {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0},
        "statistics": None
    }

    all_averages = []
    for student, grades in students_dict.items():
        avg, _, _ = calculate_grade_stats(grades)
        all_averages.append(avg)
        letter = get_letter_grade(avg)
        report["grade_distribution"][letter] += 1

    if all_averages:
        class_stats = calculate_grade_stats(tuple(all_averages))
        report["statistics"] = {
            "class_average": class_stats[0],
            "highest_student_avg": class_stats[1],
            "lowest_student_avg": class_stats[2]
        }

    return report

# Generate and display report
report = create_student_report(class_roster)
print(f"\nClass Report Summary:")
print(f"Total Students: {report['total_students']}")
print(f"Grade Distribution: {report['grade_distribution']}")
if report['statistics']:
    stats = report['statistics']
    print(f"Class Average: {stats['class_average']:.1f}")
```

## Common Mistakes

**KeyError with Dictionaries**: Accessing a non-existent key like `dict["missing_key"]` causes a KeyError. Use `dict.get("missing_key")` or check if the key exists first with `if "key" in dict:`.

**Trying to Modify Tuples**: Tuples are immutable. Writing `my_tuple[0] = new_value` causes a TypeError. If you need to change data, use a list instead or create a new tuple.

**Forgetting Comma in Single-Item Tuples**: Writing `single = (42)` creates an integer, not a tuple. Use `single = (42,)` with a trailing comma to create a tuple.

**Using Mutable Objects as Dictionary Keys**: Lists can't be dictionary keys because they're mutable. Use tuples instead: `{(1, 2): "point"}` works, but `{[1, 2]: "point"}` doesn't.

## Practice Challenge

Create a library management system using dictionaries and tuples. Each book should be a dictionary with title, author, ISBN, and availability status. Store patron information as tuples (name, ID, contact). Implement functions to: add books, check out books, return books, search by author or title, and display overdue books. Use appropriate data structures and handle cases where books or patrons don't exist.

## Moving Forward

Now that you can organize data effectively with dictionaries and tuples, let's learn how to persist this data by reading from and writing to files—essential skills for creating programs that work with external data.

---

# Section 11: File Input/Output

## Introduction

File input/output (I/O) allows your programs to read data from files and save results to files. This capability transforms your programs from simple calculators into tools that can process real-world data, generate reports, and maintain information between program runs. Whether you're analyzing data, creating logs, or building applications that store user information, file I/O is essential.

## Core Concepts

**File Objects**: When you open a file in Python, you get a file object that provides methods for reading and writing. This object acts as a connection between your program and the file on disk.

**File Modes**: Files can be opened in different modes—reading ('r'), writing ('w'), appending ('a'), and binary modes. The mode determines what operations you can perform and how the file is handled.

**The with Statement**: Python's context manager for files automatically handles opening and closing files safely. It ensures files are properly closed even if errors occur, preventing data loss and resource leaks.

**Text vs. Binary Files**: Text files contain human-readable characters and are processed line by line. Binary files contain raw data and require special handling. Most beginners work primarily with text files.

**File Paths**: Understanding how to specify file locations using absolute paths (full path from root) and relative paths (relative to your program's location) is crucial for file operations.

**CSV Files**: Comma-Separated Values files are a common format for storing tabular data. Python's csv module makes working with these files straightforward and reliable.

## Code Examples

**Basic File Reading**:
```python
# Reading entire file at once
try:
    with open("sample.txt", "r") as file:
        content = file.read()
        print("File contents:")
        print(content)
except FileNotFoundError:
    print("File 'sample.txt' not found!")

# Reading file line by line
try:
    with open("sample.txt", "r") as file:
        print("Reading line by line:")
        line_number = 1
        for line in file:
            print(f"Line {line_number}: {line.strip()}")  # strip() removes newline
            line_number += 1
except FileNotFoundError:
    print("File not found!")

# Reading all lines into a list
try:
    with open("sample.txt", "r") as file:
        lines = file.readlines()
        print(f"File has {len(lines)} lines")
        for i, line in enumerate(lines, 1):
            print(f"{i}: {line.rstrip()}")  # rstrip() removes trailing whitespace
except FileNotFoundError:
    print("File not found!")
```

**Writing to Files**:
```python
# Writing to a new file (overwrites if exists)
data_to_write = ["Python is awesome!", "File I/O is powerful!", "Learning is fun!"]

with open("output.txt", "w") as file:
    for line in data_to_write:
        file.write(line + "\n")  # write() doesn't add newlines automatically

print("Data written to output.txt")

# Appending to a file
additional_data = "This line is appended!"

with open("output.txt", "a") as file:
    file.write(additional_data + "\n")

print("Data appended to output.txt")

# Writing multiple lines at once
more_lines = ["Line 1\n", "Line 2\n", "Line 3\n"]

with open("multiple_lines.txt", "w") as file:
    file.writelines(more_lines)

# Safer writing with error handling
def write_user_data(filename, user_info):
    try:
        with open(filename, "w") as file:
            for key, value in user_info.items():
                file.write(f"{key}: {value}\n")
        print(f"User data saved to {filename}")
        return True
    except PermissionError:
        print(f"Permission denied: Cannot write to {filename}")
        return False
    except Exception as e:
        print(f"Error writing file: {e}")
        return False

# Example usage
user = {"name": "Alice", "age": 25, "city": "Boston", "email": "alice@email.com"}
write_user_data("user_profile.txt", user)
```

**Working with CSV Files**:
```python
import csv

# Writing CSV data
students = [
    ["Name", "Age", "Grade", "Subject"],
    ["Alice", 20, "A", "Math"],
    ["Bob", 19, "B+", "Science"],
    ["Charlie", 21, "A-", "English"],
    ["Diana", 20, "A", "History"]
]

# Write CSV file
with open("students.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file created: students.csv")

# Reading CSV data
print("\nReading CSV data:")
try:
    with open("students.csv", "r") as file:
        reader = csv.reader(file)
        for row_num, row in enumerate(reader, 1):
            if row_num == 1:  # Header row
                print("Headers:", " | ".join(row))
                print("-" * 40)
            else:
                print(f"{row[0]}: Age {row[1]}, Grade {row[2]} in {row[3]}")
except FileNotFoundError:
    print("CSV file not found!")

# Working with CSV dictionaries (more readable)
print("\nUsing CSV DictReader:")
try:
    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)
        for student in reader:
            print(f"{student['Name']} is {student['Age']} years old "
                  f"and got {student['Grade']} in {student['Subject']}")
except FileNotFoundError:
    print("CSV file not found!")
```

**Real-World Application - Grade Book System**:
```python
import csv
from datetime import datetime

class GradeBook:
    def __init__(self, filename="gradebook.csv"):
        self.filename = filename
        self.students = {}
        self.load_data()

    def load_data(self):
        """Load existing grade data from CSV file."""
        try:
            with open(self.filename, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    name = row["Name"]
                    # Convert grades back to numbers
                    grades = []
                    for i in range(1, 6):  # Assuming max 5 assignments
                        grade_key = f"Assignment_{i}"
                        if grade_key in row and row[grade_key]:
                            try:
                                grades.append(float(row[grade_key]))
                            except ValueError:
                                pass  # Skip invalid grades
                    self.students[name] = grades
            print(f"Loaded data for {len(self.students)} students.")
        except FileNotFoundError:
            print("No existing gradebook found. Starting fresh.")
            self.students = {}

    def add_student(self, name):
        """Add a new student to the gradebook."""
        if name not in self.students:
            self.students[name] = []
            print(f"Added student: {name}")
        else:
            print(f"Student {name} already exists!")

    def add_grade(self, name, grade):
        """Add a grade for a student."""
        if name in self.students:
            self.students[name].append(float(grade))
            print(f"Added grade {grade} for {name}")
        else:
            print(f"Student {name} not found!")

    def calculate_average(self, grades):
        """Calculate average grade."""
        return sum(grades) / len(grades) if grades else 0

    def save_data(self):
        """Save all data to CSV file."""
        try:
            with open(self.filename, "w", newline='') as file:
                # Determine maximum number of assignments
                max_assignments = max(len(grades) for grades in self.students.values()) if self.students else 0

                # Create headers
                headers = ["Name"] + [f"Assignment_{i+1}" for i in range(max_assignments)] + ["Average"]

                writer = csv.DictWriter(file, fieldnames=headers)
                writer.writeheader()

                for name, grades in self.students.items():
                    row = {"Name": name}
                    # Add individual grades
                    for i, grade in enumerate(grades):
                        row[f"Assignment_{i+1}"] = grade
                    # Add average
                    row["Average"] = f"{self.calculate_average(grades):.2f}"
                    writer.writerow(row)

            print(f"Data saved to {self.filename}")
        except Exception as e:
            print(f"Error saving data: {e}")

    def display_grades(self):
        """Display all student grades."""
        if not self.students:
            print("No students in gradebook.")
            return

        print("\nGradebook Summary:")
        print("=" * 50)
        for name, grades in sorted(self.students.items()):
            if grades:
                avg = self.calculate_average(grades)
                print(f"{name}: {grades} (Average: {avg:.2f})")
            else:
                print(f"{name}: No grades yet")

    def generate_report(self):
        """Generate a detailed report and save to file."""
        report_filename = f"grade_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        try:
            with open(report_filename, "w") as file:
                file.write("GRADE REPORT\n")
                file.write("=" * 50 + "\n")
                file.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

                if not self.students:
                    file.write("No students in gradebook.\n")
                    return

                all_averages = []
                for name, grades in sorted(self.students.items()):
                    file.write(f"Student: {name}\n")
                    if grades:
                        avg = self.calculate_average(grades)
                        all_averages.append(avg)
                        file.write(f"  Grades: {', '.join(map(str, grades))}\n")
                        file.write(f"  Average: {avg:.2f}\n")
                        file.write(f"  Letter Grade: {self.get_letter_grade(avg)}\n")
                    else:
                        file.write("  No grades recorded\n")
                    file.write("\n")

                # Class statistics
                if all_averages:
                    file.write("CLASS STATISTICS:\n")
                    file.write(f"  Class Average: {sum(all_averages)/len(all_averages):.2f}\n")
                    file.write(f"  Highest Average: {max(all_averages):.2f}\n")
                    file.write(f"  Lowest Average: {min(all_averages):.2f}\n")

            print(f"Report saved to {report_filename}")
        except Exception as e:
            print(f"Error generating report: {e}")

    def get_letter_grade(self, average):
        """Convert numeric average to letter grade."""
        if average >= 90: return "A"
        elif average >= 80: return "B"
        elif average >= 70: return "C"
        elif average >= 60: return "D"
        else: return "F"

# Example usage of the gradebook system
def run_gradebook():
    gradebook = GradeBook()

    while True:
        print("\nGradebook Options:")
        print("1. Add student")
        print("2. Add grade")
        print("3. Display grades")
        print("4. Save data")
        print("5. Generate report")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip().title()
            if name:
                gradebook.add_student(name)
        elif choice == "2":
            name = input("Enter student name: ").strip().title()
            try:
                grade = float(input("Enter grade: "))
                if 0 <= grade <= 100:
                    gradebook.add_grade(name, grade)
                else:
                    print("Grade must be between 0 and 100!")
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "3":
            gradebook.display_grades()
        elif choice == "4":
            gradebook.save_data()
        elif choice == "5":
            gradebook.generate_report()
        elif choice == "6":
            gradebook.save_data()  # Auto-save on exit
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

# Uncomment to run the gradebook system:
# run_gradebook()
```

## Common Mistakes

**Not Using the with Statement**: Opening files with `file = open("filename")` without using `with` can lead to files not being properly closed, especially if errors occur.

**Forgetting File Modes**: Opening a file for reading ('r') when you want to write, or vice versa, causes errors. Always specify the correct mode for your intended operation.

**Path Issues**: Using hardcoded file paths that only work on your computer. Use relative paths or handle path differences between operating systems.

**Not Handling File Exceptions**: Files might not exist, you might not have permissions, or disk space might be full. Always use try/except blocks for file operations.

**Mixing Text and Binary Modes**: Opening a binary file in text mode or vice versa can corrupt data or cause errors. Be explicit about which type you need.

## Practice Challenge

Create a personal expense tracker that saves data to CSV files. Allow users to add expenses with categories (food, transportation, entertainment), amounts, and dates. Provide functions to: view all expenses, calculate totals by category, generate monthly reports, and export data to different formats. Handle file errors gracefully and ensure data persistence between program runs.

## Moving Forward

File I/O completes your ability to create practical programs that work with real data. Now let's learn about error handling—the techniques that make your programs robust and user-friendly when things go wrong.

---

# Section 12: Error Handling and Debugging

## Introduction

Errors are inevitable in programming—files might not exist, users might enter invalid data, or network connections might fail. Rather than letting your program crash, Python provides error handling mechanisms that let you anticipate problems and respond gracefully. Good error handling makes your programs more robust, user-friendly, and professional.

## Core Concepts

**Types of Errors**: Python has different error types for different problems—SyntaxError for code mistakes, ValueError for inappropriate values, FileNotFoundError for missing files, and many others. Understanding error types helps you handle them appropriately.

**try/except Blocks**: The fundamental error handling structure. Code that might cause errors goes in the `try` block, and code to handle errors goes in `except` blocks. This prevents crashes and allows graceful recovery.

**Exception Hierarchy**: Python errors are organized in a hierarchy. You can catch specific errors (like ValueError) or broader categories (like Exception). More specific handling usually provides better user experience.

**finally and else Clauses**: The `finally` block runs whether or not an error occurred, perfect for cleanup operations. The `else` block runs only if no errors occurred in the try block.

**Raising Exceptions**: You can deliberately trigger errors using the `raise` statement when your code detects invalid conditions. This helps create more robust and predictable programs.

**Debugging Strategies**: Systematic approaches to finding and fixing bugs, including print statements, understanding error messages, and testing edge cases.

## Code Examples

**Basic Exception Handling**:
```python
# Handling division by zero
def safe_divide(a, b):
    try:
        result = a / b
        print(f"{a} ÷ {b} = {result}")
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None

# Test the function
safe_divide(10, 2)    # Works normally
safe_divide(10, 0)    # Handles the error gracefully

# Multiple exception types
def get_list_item(my_list, index):
    try:
        value = my_list[index]
        print(f"Item at index {index}: {value}")
        return value
    except IndexError:
        print(f"Error: Index {index} is out of range!")
        return None
    except TypeError:
        print("Error: Index must be a number!")
        return None

# Test with different error conditions
numbers = [10, 20, 30, 40, 50]
get_list_item(numbers, 2)      # Works: returns 30
get_list_item(numbers, 10)     # IndexError
get_list_item(numbers, "two")  # TypeError
```

**User Input Validation**:
```python
def get_valid_integer(prompt, min_value=None, max_value=None):
    """Get a valid integer from user with optional range checking."""
    while True:
        try:
            value = int(input(prompt))

            # Check range if specified
            if min_value is not None and value < min_value:
                print(f"Value must be at least {min_value}")
                continue
            if max_value is not None and value > max_value:
                print(f"Value must be at most {max_value}")
                continue

            return value

        except ValueError:
            print("Please enter a valid integer!")
        except KeyboardInterrupt:  # Handle Ctrl+C gracefully
            print("\nOperation cancelled by user.")
            return None

def get_valid_choice(prompt, valid_choices):
    """Get a valid choice from a list of options."""
    while True:
        try:
            choice = input(prompt).strip().lower()
            if choice in valid_choices:
                return choice
            else:
                print(f"Invalid choice. Please choose from: {', '.join(valid_choices)}")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return None

# Example usage
age = get_valid_integer("Enter your age (0-120): ", 0, 120)
if age is not None:
    print(f"Your age is {age}")

choice = get_valid_choice("Choose (yes/no/maybe): ", ["yes", "no", "maybe"])
if choice:
    print(f"You chose: {choice}")
```

**File Operations with Error Handling**:
```python
def safe_file_read(filename):
    """Safely read a file with comprehensive error handling."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(f"Successfully read {len(content)} characters from {filename}")
            return content

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return None
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'!")
        return None
    except UnicodeDecodeError:
        print(f"Error: '{filename}' contains invalid characters!")
        return None
    except Exception as e:
        print(f"Unexpected error reading '{filename}': {e}")
        return None

def safe_file_write(filename, content):
    """Safely write to a file with error handling."""
    try:
        with open(filename, 'w') as file:
            file.write(content)
            print(f"Successfully wrote to {filename}")
            return True

    except PermissionError:
        print(f"Error: Permission denied to write to '{filename}'!")
        return False
    except OSError as e:
        print(f"Error: Cannot write to '{filename}': {e}")
        return False
    except Exception as e:
        print(f"Unexpected error writing to '{filename}': {e}")
        return False

# Usage examples
content = safe_file_read("data.txt")
if content:
    processed_content = content.upper()
    safe_file_write("output.txt", processed_content)
```

**Custom Exceptions and Validation**:
```python
# Creating custom exception classes
class InvalidGradeError(Exception):
    """Raised when a grade is outside the valid range."""
    pass

class StudentNotFoundError(Exception):
    """Raised when trying to access a non-existent student."""
    pass

class GradeValidator:
    """Class for managing and validating student grades."""

    def __init__(self):
        self.students = {}

    def add_student(self, name):
        """Add a new student."""
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty!")

        name = name.strip().title()
        if name in self.students:
            raise ValueError(f"Student '{name}' already exists!")

        self.students[name] = []
        print(f"Added student: {name}")

    def add_grade(self, name, grade):
        """Add a grade for a student with validation."""
        name = name.strip().title()

        # Check if student exists
        if name not in self.students:
            raise StudentNotFoundError(f"Student '{name}' not found!")

        # Validate grade
        try:
            grade = float(grade)
        except (ValueError, TypeError):
            raise ValueError("Grade must be a number!")

        if not (0 <= grade <= 100):
            raise InvalidGradeError(f"Grade must be between 0 and 100, got {grade}")

        self.students[name].append(grade)
        print(f"Added grade {grade} for {name}")

    def get_average(self, name):
        """Calculate student's average grade."""
        name = name.strip().title()

        if name not in self.students:
            raise StudentNotFoundError(f"Student '{name}' not found!")

        grades = self.students[name]
        if not grades:
            raise ValueError(f"No grades recorded for {name}")

        return sum(grades) / len(grades)

# Using the validator with proper error handling
def run_grade_system():
    validator = GradeValidator()

    while True:
        try:
            print("\nOptions: add_student, add_grade, get_average, quit")
            action = input("Choose action: ").strip().lower()

            if action == "quit":
                break
            elif action == "add_student":
                name = input("Enter student name: ")
                validator.add_student(name)
            elif action == "add_grade":
                name = input("Enter student name: ")
                grade = input("Enter grade: ")
                validator.add_grade(name, grade)
            elif action == "get_average":
                name = input("Enter student name: ")
                average = validator.get_average(name)
                print(f"{name}'s average: {average:.2f}")
            else:
                print("Invalid action!")

        except StudentNotFoundError as e:
            print(f"Student Error: {e}")
        except InvalidGradeError as e:
            print(f"Grade Error: {e}")
        except ValueError as e:
            print(f"Input Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")

# Uncomment to run:
# run_grade_system()
```

**Debugging Techniques**:
```python
def debug_example():
    """Demonstration of debugging techniques."""

    # 1. Using print statements for debugging
    def calculate_total(prices):
        print(f"DEBUG: Input prices: {prices}")  # Debug output
        total = 0
        for i, price in enumerate(prices):
            print(f"DEBUG: Processing item {i}: {price}")  # Debug step-by-step
            total += price
            print(f"DEBUG: Running total: {total}")
        print(f"DEBUG: Final total: {total}")
        return total

    # 2. Debugging with try/except to isolate problems
    def safe_calculate(data):
        try:
            result = sum(data) / len(data)
            print(f"Average calculated: {result}")
            return result
        except ZeroDivisionError:
            print("DEBUG: Empty list provided!")
            return 0
        except TypeError as e:
            print(f"DEBUG: Invalid data type in list: {e}")
            print(f"DEBUG: Data was: {data}")
            return None

    # 3. Validating assumptions with assertions
    def process_score(score):
        assert isinstance(score, (int, float)), f"Score must be numeric, got {type(score)}"
        assert 0 <= score <= 100, f"Score must be 0-100, got {score}"

        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        else:
            return "F"

    # Test the debugging functions
    print("Testing calculate_total:")
    calculate_total([10.99, 5.50, 3.25])

    print("\nTesting safe_calculate:")
    safe_calculate([1, 2, 3, 4, 5])
    safe_calculate([])  # Empty list
    safe_calculate([1, "two", 3])  # Mixed types

    print("\nTesting process_score:")
    try:
        print(process_score(95))  # Should work
        print(process_score(150))  # Should fail assertion
    except AssertionError as e:
        print(f"Assertion failed: {e}")

# Run debugging example
debug_example()
```

## Common Mistakes

**Catching All Exceptions Blindly**: Using `except Exception:` without specific handling can mask important errors. Be as specific as possible with your exception handling.

**Empty Except Blocks**: Writing `except: pass` silently ignores all errors, making debugging nearly impossible. Always at least log what happened.

**Not Re-raising When Appropriate**: Sometimes you need to handle an error partially then let it propagate. Use `raise` without arguments to re-raise the current exception.

**Overusing Exceptions for Control Flow**: Don't use try/except for normal program logic. Exceptions should handle exceptional conditions, not regular program flow.

## Practice Challenge

Create a robust file-based contact manager that handles all possible errors gracefully. Users should be able to add, search, update, and delete contacts stored in a CSV file. Handle file permission errors, corrupted data, invalid input, and system interruptions. Include comprehensive input validation and provide helpful error messages that guide users toward correct actions.

## Moving Forward

Error handling completes your foundation in Python programming. You now have the skills to write robust, user-friendly programs that handle real-world challenges gracefully.

---

# Summary and Next Steps

Congratulations! You've completed your journey through Python's fundamental concepts. Let's review what you've accomplished and explore where to go next.

## What You've Learned

You've mastered the core building blocks of Python programming:

**Foundation Skills**: You understand Python syntax, variables, data types, and how to get input and display output. You can manipulate strings effectively and use operators to perform calculations and comparisons.

**Control Flow**: You can make your programs intelligent with conditional statements and efficient with loops. These skills let you create programs that respond to different situations and handle repetitive tasks automatically.

**Data Organization**: You've learned to work with Python's essential data structures—lists for ordered collections, dictionaries for key-value relationships, and tuples for immutable groupings. These tools let you organize and manipulate complex data effectively.

**Code Organization**: Functions allow you to write reusable, maintainable code. You can break complex problems into manageable pieces and create programs that are easy to understand and modify.

**Practical Skills**: File I/O capabilities mean your programs can work with real-world data, save results, and persist information between runs. Error handling ensures your programs are robust and user-friendly.

## Your Programming Toolkit

With these fundamentals, you can create substantial programs that solve real problems. You have the skills to build calculators, data analyzers, simple games, file processors, and basic automation tools. More importantly, you understand how to think programmatically and break down problems into code solutions.

## Continuing Your Python Journey

Python is a vast language with many specialized areas. Consider exploring:

**Web Development**: Frameworks like Django and Flask let you build websites and web applications. **Data Science**: Libraries like pandas, NumPy, and matplotlib make Python excellent for data analysis and visualization. **Automation**: Python excels at automating repetitive tasks, from file management to web scraping. **Game Development**: Libraries like Pygame offer a fun way to apply your programming skills creatively.

## Building Strong Foundations

Practice regularly with small projects. Start with programs that solve problems you actually have—personal budgets, todo lists, or data organizers. Read other people's code to learn new techniques. Join Python communities online where you can ask questions and help others.

Most importantly, remember that becoming proficient at programming is a journey, not a destination. Every expert programmer started exactly where you are now. With the solid foundation you've built, you're well-equipped to continue learning and growing as a Python programmer.

The world of programming is vast and exciting. Take these fundamentals and use them to build something amazing!

---

*End of Guide*
