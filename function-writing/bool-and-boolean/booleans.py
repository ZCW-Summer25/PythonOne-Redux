"""
Boolean and Logic Exercises - Complete the functions below
Run this file with: python topic.py
Or work interactively with: python3 -i topic.py
"""

# Exercise 1: Basic Boolean Operations
def logical_and(a, b):
    """Return True if both a and b are True."""
    # Your code here
    pass

def logical_or(a, b):
    """Return True if either a or b (or both) are True."""
    # Your code here
    pass

def logical_not(value):
    """Return the opposite of the boolean value."""
    # Your code here
    pass

# Exercise 2: Boolean from Comparisons
def is_equal(a, b):
    """Return True if a equals b."""
    # Your code here
    pass

def is_greater_than(a, b):
    """Return True if a is greater than b."""
    # Your code here
    pass

def is_between(value, min_val, max_val):
    """Return True if value is between min_val and max_val (inclusive)."""
    # Your code here
    pass

# Exercise 3: String Boolean Tests
def is_empty_string(text):
    """Return True if string is empty or only whitespace."""
    # Your code here
    pass

def starts_with_vowel(word):
    """Return True if word starts with a vowel (a, e, i, o, u)."""
    # Your code here
    pass

def contains_digit(text):
    """Return True if text contains at least one digit."""
    # Your code here
    pass

# Exercise 4: List Boolean Tests
def is_empty_list(items):
    """Return True if list is empty."""
    # Your code here
    pass

def all_positive(numbers):
    """Return True if all numbers in the list are positive."""
    # Your code here
    pass

def any_negative(numbers):
    """Return True if any number in the list is negative."""
    # Your code here
    pass

# Exercise 5: Complex Boolean Logic
def is_valid_triangle(a, b, c):
    """Return True if three sides can form a valid triangle."""
    # Triangle inequality: sum of any two sides > third side
    # Your code here
    pass

def is_leap_year(year):
    """Return True if year is a leap year."""
    # Leap year: divisible by 4, but not by 100 unless also divisible by 400
    # Your code here
    pass

def is_valid_password(password):
    """Return True if password meets criteria."""
    # Criteria: at least 8 chars, has uppercase, lowercase, and digit
    # Your code here
    pass

# Exercise 6: Boolean with Multiple Conditions
def can_drive(age, has_license, has_car):
    """Return True if person can drive."""
    # Must be 16+, have license, and have access to car
    # Your code here
    pass

def is_weekend(day):
    """Return True if day is Saturday or Sunday."""
    # Your code here
    pass

def is_business_hour(hour):
    """Return True if hour is between 9 AM and 5 PM (inclusive)."""
    # Your code here
    pass

# Exercise 7: Boolean Logic with Sets/Lists
def has_common_element(list1, list2):
    """Return True if lists have at least one common element."""
    # Your code here
    pass

def is_subset(small_list, large_list):
    """Return True if all elements of small_list are in large_list."""
    # Your code here
    pass

def are_anagrams(word1, word2):
    """Return True if words are anagrams (same letters, different order)."""
    # Your code here
    pass

# Exercise 8: Advanced Boolean Logic
def is_palindrome_phrase(phrase):
    """Return True if phrase is palindrome (ignoring spaces and case)."""
    # Your code here
    pass

def is_perfect_number(n):
    """Return True if n equals sum of its proper divisors."""
    # Perfect number: 6 = 1 + 2 + 3 (its proper divisors)
    # Your code here
    pass

def satisfies_all_conditions(value, conditions):
    """Return True if value satisfies all condition functions."""
    # conditions is a list of functions that return boolean
    # Your code here
    pass

# Exercise 9: Boolean Short-Circuit Evaluation
def safe_divide_check(a, b):
    """Return True if division a/b is safe (b is not zero)."""
    # Your code here
    pass

def safe_access_check(items, index):
    """Return True if accessing items[index] is safe."""
    # Your code here
    pass

def conditional_operation(condition, operation, value):
    """Return True if condition is True AND operation(value) is True."""
    # Use short-circuit evaluation to avoid calling operation if condition is False
    # Your code here
    pass

def run_tests():
    """Test all the functions to verify they work correctly."""
    print("Testing Basic Boolean Operations:")
    print(f"logical_and(True, True): {logical_and(True, True)}")      # Should print True
    print(f"logical_and(True, False): {logical_and(True, False)}")    # Should print False
    print(f"logical_or(True, False): {logical_or(True, False)}")      # Should print True
    print(f"logical_or(False, False): {logical_or(False, False)}")    # Should print False
    print(f"logical_not(True): {logical_not(True)}")                  # Should print False

    print("\nTesting Boolean from Comparisons:")
    print(f"is_equal(5, 5): {is_equal(5, 5)}")                       # Should print True
    print(f"is_greater_than(7, 3): {is_greater_than(7, 3)}")         # Should print True
    print(f"is_between(5, 1, 10): {is_between(5, 1, 10)}")           # Should print True
    print(f"is_between(15, 1, 10): {is_between(15, 1, 10)}")         # Should print False

    print("\nTesting String Boolean Tests:")
    print(f"is_empty_string(''): {is_empty_string('')}")             # Should print True
    print(f"is_empty_string('   '): {is_empty_string('   ')}")       # Should print True
    print(f"starts_with_vowel('apple'): {starts_with_vowel('apple')}")  # Should print True
    print(f"starts_with_vowel('banana'): {starts_with_vowel('banana')}")  # Should print False
    print(f"contains_digit('hello123'): {contains_digit('hello123')}")   # Should print True

    print("\nTesting List Boolean Tests:")
    print(f"is_empty_list([]): {is_empty_list([])}")                 # Should print True
    print(f"all_positive([1, 2, 3]): {all_positive([1, 2, 3])}")     # Should print True
    print(f"all_positive([1, -2, 3]): {all_positive([1, -2, 3])}")   # Should print False
    print(f"any_negative([1, -2, 3]): {any_negative([1, -2, 3])}")   # Should print True

    print("\nTesting Complex Boolean Logic:")
    print(f"is_valid_triangle(3, 4, 5): {is_valid_triangle(3, 4, 5)}")  # Should print True
    print(f"is_valid_triangle(1, 1, 5): {is_valid_triangle(1, 1, 5)}")  # Should print False
    print(f"is_leap_year(2020): {is_leap_year(2020)}")               # Should print True
    print(f"is_leap_year(2021): {is_leap_year(2021)}")               # Should print False
    print(f"is_valid_password('Password123'): {is_valid_password('Password123')}")  # Should print True

    print("\nTesting Multiple Conditions:")
    print(f"can_drive(18, True, True): {can_drive(18, True, True)}")  # Should print True
    print(f"can_drive(15, True, True): {can_drive(15, True, True)}")  # Should print False
    print(f"is_weekend('Saturday'): {is_weekend('Saturday')}")        # Should print True
    print(f"is_weekend('Monday'): {is_weekend('Monday')}")            # Should print False
    print(f"is_business_hour(10): {is_business_hour(10)}")            # Should print True
    print(f"is_business_hour(20): {is_business_hour(20)}")            # Should print False

    print("\nTesting Sets/Lists Logic:")
    print(f"has_common_element([1, 2], [2, 3]): {has_common_element([1, 2], [2, 3])}")  # Should print True
    print(f"is_subset([1, 2], [1, 2, 3]): {is_subset([1, 2], [1, 2, 3])}")  # Should print True
    print(f"are_anagrams('listen', 'silent'): {are_anagrams('listen', 'silent')}")  # Should print True

    print("\nTesting Advanced Logic:")
    print(f"is_palindrome_phrase('A man a plan a canal Panama'): {is_palindrome_phrase('A man a plan a canal Panama')}")  # Should print True
    print(f"is_perfect_number(6): {is_perfect_number(6)}")           # Should print True
    print(f"is_perfect_number(8): {is_perfect_number(8)}")           # Should print False

    print("\nTesting Safety Checks:")
    print(f"safe_divide_check(10, 2): {safe_divide_check(10, 2)}")   # Should print True
    print(f"safe_divide_check(10, 0): {safe_divide_check(10, 0)}")   # Should print False
    print(f"safe_access_check([1, 2, 3], 1): {safe_access_check([1, 2, 3], 1)}")  # Should print True
    print(f"safe_access_check([1, 2, 3], 5): {safe_access_check([1, 2, 3], 5)}")  # Should print False

if __name__ == "__main__":
    print("Python Boolean and Logic Exercises")
    print("=" * 45)
    print("Complete the functions above, then run this file to test them.")
    print("Uncomment the line below when you're ready to test:")
    print()
    # run_tests()  # Uncomment this line to run tests