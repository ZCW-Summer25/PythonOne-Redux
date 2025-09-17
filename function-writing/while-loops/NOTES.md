# Python While Loops: Complete Guide

While loops are Python's tool for repeating code based on a condition. Unlike for loops that iterate over sequences, while loops continue executing as long as a condition remains true. They're essential for scenarios where you don't know in advance how many iterations you'll need.

## Understanding While Loops

A while loop repeatedly executes a block of code as long as a condition evaluates to `True`:

```python
# Basic while loop structure
while condition:
    # Code to repeat
    # Usually something that can change the condition

# Simple example
count = 0
while count < 5:
    print(f"Count is {count}")
    count += 1  # This eventually makes the condition false
print("Loop finished")
```

## The Loop Condition

The condition in a while loop can be any expression that evaluates to a boolean value:

```python
# Numeric conditions
x = 10
while x > 0:
    print(x)
    x -= 1

# String conditions
user_input = ""
while user_input != "quit":
    user_input = input("Enter command (or 'quit' to exit): ")
    print(f"You entered: {user_input}")

# Boolean variables
running = True
counter = 0
while running:
    counter += 1
    print(f"Iteration {counter}")
    if counter >= 3:
        running = False
```

## Common While Loop Patterns

### Input Validation
```python
# Keep asking until valid input
def get_positive_number():
    while True:
        try:
            num = float(input("Enter a positive number: "))
            if num > 0:
                return num
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")

# Usage
number = get_positive_number()
print(f"You entered: {number}")
```

### Menu Systems
```python
def show_menu():
    print("\n--- Menu ---")
    print("1. Option A")
    print("2. Option B")
    print("3. Quit")

def main_program():
    choice = ""
    while choice != "3":
        show_menu()
        choice = input("Enter your choice: ")
        
        if choice == "1":
            print("You selected Option A")
        elif choice == "2":
            print("You selected Option B")
        elif choice == "3":
            print("Goodbye!")
        else:
            print("Invalid choice. Please try again.")
```

### Countdown Timer
```python
import time

def countdown(seconds):
    while seconds > 0:
        print(f"Time remaining: {seconds} seconds")
        time.sleep(1)
        seconds -= 1
    print("Time's up!")

# countdown(5)  # Uncomment to run
```

### Game Loop
```python
def simple_guessing_game():
    import random
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False
    
    print("I'm thinking of a number between 1 and 100!")
    
    while not guessed:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Correct! You guessed it in {attempts} attempts!")
                guessed = True
        except ValueError:
            print("Please enter a valid number.")
```

## Control Flow: break and continue

### break Statement
The `break` statement immediately exits the loop:

```python
# Search for an item
items = ['apple', 'banana', 'cherry', 'date']
search_term = 'cherry'

i = 0
while i < len(items):
    if items[i] == search_term:
        print(f"Found {search_term} at index {i}")
        break
    i += 1
else:
    print(f"{search_term} not found")

# Infinite loop with break condition
while True:
    command = input("Enter command ('help' for options, 'exit' to quit): ")
    
    if command == 'exit':
        print("Goodbye!")
        break
    elif command == 'help':
        print("Available commands: help, status, exit")
    elif command == 'status':
        print("System is running normally")
    else:
        print("Unknown command. Type 'help' for options.")
```

### continue Statement
The `continue` statement skips the rest of the current iteration:

```python
# Process only even numbers
num = 0
while num < 10:
    num += 1
    if num % 2 != 0:
        continue  # Skip odd numbers
    print(f"Processing even number: {num}")

# Skip invalid input
while True:
    user_input = input("Enter a positive number (or 'done' to finish): ")
    
    if user_input == 'done':
        break
    
    try:
        number = float(user_input)
        if number <= 0:
            print("Number must be positive")
            continue
        print(f"Processing: {number}")
    except ValueError:
        print("Invalid input, please enter a number")
        continue
```

## else Clause with While Loops

Like for loops, while loops can have an `else` clause that executes when the loop condition becomes false (but not when broken out of):

```python
# Search with else clause
def find_item(items, target):
    i = 0
    while i < len(items):
        if items[i] == target:
            print(f"Found {target} at index {i}")
            break
        i += 1
    else:
        print(f"{target} not found in the list")

# Examples
find_item([1, 2, 3, 4, 5], 3)  # Found 3 at index 2
find_item([1, 2, 3, 4, 5], 6)  # 6 not found in the list

# Password attempts
def check_password():
    attempts = 0
    max_attempts = 3
    
    while attempts < max_attempts:
        password = input("Enter password: ")
        if password == "secret123":
            print("Access granted!")
            break
        attempts += 1
        print(f"Wrong password. {max_attempts - attempts} attempts remaining.")
    else:
        print("Access denied. Too many failed attempts.")
```

## Common Accumulation Patterns

### Running Totals
```python
# Calculate sum until user enters 0
total = 0
while True:
    try:
        num = float(input("Enter a number (0 to stop): "))
        if num == 0:
            break
        total += num
        print(f"Running total: {total}")
    except ValueError:
        print("Please enter a valid number")

print(f"Final total: {total}")
```

### String Building
```python
# Build a string character by character
def get_word():
    word = ""
    while True:
        char = input("Enter a character (or 'done' to finish): ")
        if char == 'done':
            break
        if len(char) == 1:
            word += char
            print(f"Current word: '{word}'")
        else:
            print("Please enter exactly one character")
    return word

# result = get_word()
```

### List Building
```python
# Collect items until done
def collect_items():
    items = []
    while True:
        item = input("Enter an item (or 'done' to finish): ")
        if item == 'done':
            break
        items.append(item)
        print(f"Items so far: {items}")
    return items

# shopping_list = collect_items()
```

## File Processing with While Loops

```python
# Read file line by line
def process_file(filename):
    try:
        with open(filename, 'r') as file:
            line_number = 1
            while True:
                line = file.readline()
                if not line:  # End of file
                    break
                print(f"Line {line_number}: {line.strip()}")
                line_number += 1
    except FileNotFoundError:
        print(f"File {filename} not found")

# Process until specific condition
def read_until_marker(filename, marker):
    try:
        with open(filename, 'r') as file:
            while True:
                line = file.readline()
                if not line:  # End of file
                    break
                if marker in line:
                    print(f"Found marker: {line.strip()}")
                    break
                print(line.strip())
    except FileNotFoundError:
        print(f"File {filename} not found")
```

## Avoiding Infinite Loops

### Common Causes of Infinite Loops
```python
# Dangerous: Condition never changes
# x = 5
# while x > 0:
#     print("This will run forever!")
#     # x never changes!

# Dangerous: Wrong condition logic
# items = [1, 2, 3, 4, 5]
# i = 0
# while i <= len(items):  # Should be < not <=
#     print(items[i])
#     i += 1
#     # Will try to access items[5] which doesn't exist

# Dangerous: Off-by-one errors
# count = 1
# while count <= 10:
#     print(count)
#     # Forgot to increment count!
```

### Safe Practices
```python
# Always ensure the condition can become false
def safe_while_example():
    counter = 0
    max_iterations = 1000  # Safety limit
    
    while counter < max_iterations:
        # Your loop logic here
        print(f"Iteration {counter}")
        
        # Always modify the condition variable
        counter += 1
        
        # Include exit conditions
        if some_exit_condition():
            break
    
    if counter >= max_iterations:
        print("Warning: Maximum iterations reached")

# Use timeouts for external dependencies
import time

def wait_for_condition(check_function, timeout_seconds=30):
    start_time = time.time()
    while True:
        if check_function():
            return True
        if time.time() - start_time > timeout_seconds:
            return False
        time.sleep(0.1)  # Small delay to prevent busy waiting
```

## While vs For Loops

### Use While When:
- You don't know how many iterations you need
- The loop depends on external conditions (user input, file availability, etc.)
- You need to wait for something to happen
- You're implementing algorithms that naturally use condition-based repetition

```python
# While loop: Unknown number of iterations
while user_wants_to_continue():
    process_user_request()

# While loop: External condition
while not network_is_available():
    wait_and_retry()
```

### Use For When:
- You know the sequence or range to iterate over
- You're processing collections of data
- You have a fixed number of iterations

```python
# For loop: Known sequence
for item in shopping_list:
    process_item(item)

# For loop: Fixed range
for i in range(10):
    perform_action()
```

## Performance Considerations

- While loops can be slower than for loops for simple iteration
- Avoid unnecessary calculations inside the condition
- Use `break` to exit early when possible
- Be careful with complex conditions that are expensive to evaluate

```python
# Inefficient: Complex condition evaluated every iteration
# while len(some_list) > 0 and calculate_something() < threshold:

# Better: Store complex calculations
list_length = len(some_list)
threshold_value = calculate_something()
while list_length > 0 and threshold_value < threshold:
    # Update values only when they change
    # ...
    list_length = len(some_list)  # Only if some_list changes
```

## Common Pitfalls

1. **Infinite loops due to unchanging conditions**:
   ```python
   # Wrong
   x = 5
   while x > 0:
       print(x)
       # x never changes!
   
   # Right
   x = 5
   while x > 0:
       print(x)
       x -= 1  # Condition will eventually become false
   ```

2. **Off-by-one errors**:
   ```python
   # Wrong
   i = 0
   while i <= len(items):  # Will go one too far
       print(items[i])
       i += 1
   
   # Right
   i = 0
   while i < len(items):
       print(items[i])
       i += 1
   ```

3. **Modifying collections during iteration**:
   ```python
   # Dangerous
   items = [1, 2, 3, 4, 5]
   i = 0
   while i < len(items):
       if items[i] % 2 == 0:
           items.remove(items[i])  # Changes list size!
       i += 1
   
   # Better
   items = [item for item in items if item % 2 != 0]
   ```

## Why While Loops Matter in Functions

As explained in the [function-writing README](../README.md), while loops are crucial for:

- **User interaction**: Getting input until it's valid, menu systems, interactive programs
- **File processing**: Reading until end of file, processing streaming data
- **Algorithm implementation**: Search algorithms, optimization, simulation
- **Error handling**: Retrying operations until they succeed
- **Real-time systems**: Game loops, server programs, monitoring systems

While loops give your functions the ability to handle uncertain conditions and dynamic scenarios. They're essential for creating robust, interactive programs that can adapt to changing circumstances and user needs.

Mastering while loops - including proper condition design, control flow, and infinite loop prevention - will make your functions more powerful and capable of handling real-world complexity.