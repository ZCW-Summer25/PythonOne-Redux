"""
Integer and int Exercises - Complete the functions below
Run this file with: python topic.py
Or work interactively with: python3 -i topic.py
"""

# Exercise 1: Basic Math Operations
def calculate_sum(a, b):
    """Return the sum of two integers."""
    # Your code here
    pass

def calculate_product(a, b):
    """Return the product of two integers."""
    # Your code here
    pass

# Exercise 2: Number Analysis
def find_larger(a, b):
    """Return the larger of two integers."""
    # Your code here
    pass

def find_absolute_value(number):
    """Return the absolute value (always positive)."""
    # Your code here
    pass

# Exercise 3: Digit Operations
def count_digits(number):
    """Count how many digits are in a positive integer."""
    # Your code here
    pass

def reverse_digits(number):
    """Reverse the digits of a positive integer (123 becomes 321)."""
    # Your code here
    pass

# Exercise 4: Number Classification
def is_prime(number):
    """Return True if number is prime (only divisible by 1 and itself)."""
    # Your code here
    pass

def is_perfect_square(number):
    """Return True if number is a perfect square."""
    # Your code here
    pass

# Exercise 5: Range Operations
def sum_range(start, end):
    """Calculate sum of all integers from start to end (inclusive)."""
    # Your code here
    pass

def count_multiples(number, limit):
    """Count how many multiples of 'number' exist up to 'limit'."""
    # Your code here
    pass

# Exercise 6: Safe String Conversion
def parse_int_safely(text):
    """Try to parse string to int, return None if it fails."""
    # Your code here
    pass

def int_to_binary(number):
    """Convert integer to binary string representation."""
    # Your code here
    pass

# Exercise 7: Mathematical Sequences
def fibonacci(n):
    """Return the nth Fibonacci number (0, 1, 1, 2, 3, 5, 8, 13...)."""
    # Your code here
    pass

def factorial(n):
    """Calculate n! (n factorial)."""
    # Your code here
    pass

# Exercise 8: Number Base Conversion
def to_binary_string(number):
    """Convert integer to binary string representation."""
    # Your code here
    pass

def from_binary_string(binary_str):
    """Convert binary string back to integer."""
    # Your code here
    pass

# Exercise 9: List Statistics
def find_max(numbers):
    """Find the maximum value in a list."""
    # Your code here
    pass

def calculate_average(numbers):
    """Calculate the average as a float."""
    # Your code here
    pass

def run_tests():
    """Test all the functions to verify they work correctly."""
    print("Testing Basic Math:")
    print(f"5 + 3 = {calculate_sum(5, 3)}")           # Should print 8
    print(f"4 * 6 = {calculate_product(4, 6)}")       # Should print 24

    print("\nTesting Number Analysis:")
    print(f"Larger of 10, 7: {find_larger(10, 7)}")   # Should print 10
    print(f"Absolute of -5: {find_absolute_value(-5)}") # Should print 5
    print(f"Absolute of 3: {find_absolute_value(3)}")   # Should print 3

    print("\nTesting Digit Operations:")
    print(f"Digits in 12345: {count_digits(12345)}")   # Should print 5
    print(f"Digits in 7: {count_digits(7)}")           # Should print 1
    print(f"Reverse 123: {reverse_digits(123)}")       # Should print 321
    print(f"Reverse 1000: {reverse_digits(1000)}")     # Should print 1

    print("\nTesting Number Classification:")
    print(f"Is 17 prime? {is_prime(17)}")              # Should print True
    print(f"Is 15 prime? {is_prime(15)}")              # Should print False
    print(f"Is 16 perfect square? {is_perfect_square(16)}") # Should print True
    print(f"Is 15 perfect square? {is_perfect_square(15)}") # Should print False

    print("\nTesting Range Operations:")
    print(f"Sum 1 to 5: {sum_range(1, 5)}")           # Should print 15
    print(f"Sum 3 to 7: {sum_range(3, 7)}")           # Should print 25
    print(f"Multiples of 3 up to 10: {count_multiples(3, 10)}") # Should print 3 (3,6,9)

    print("\nTesting String Conversion:")
    print(f"Parse '123': {parse_int_safely('123')}")   # Should print 123
    print(f"Parse 'abc': {parse_int_safely('abc')}")   # Should print None
    print(f"10 to binary: {int_to_binary(10)}")        # Should print '1010'

    print("\nTesting Mathematical Sequences:")
    print(f"Fibonacci(0): {fibonacci(0)}")            # Should print 0
    print(f"Fibonacci(6): {fibonacci(6)}")            # Should print 8
    print(f"Factorial(5): {factorial(5)}")            # Should print 120

    print("\nTesting Number Conversion:")
    print(f"10 in binary: {to_binary_string(10)}")    # Should print "1010"
    print(f"Binary 1010: {from_binary_string('1010')}") # Should print 10

    print("\nTesting List Statistics:")
    test_list = [1, 5, 3, 9, 2]
    print(f"Max of [1,5,3,9,2]: {find_max(test_list)}") # Should print 9
    print(f"Average of [1,5,3,9,2]: {calculate_average(test_list)}") # Should print 4.0

if __name__ == "__main__":
    print("Python Integer Exercises")
    print("=" * 40)
    print("Complete the functions above, then run this file to test them.")
    print("Uncomment the line below when you're ready to test:")
    print()
    # run_tests()  # Uncomment this line to run tests