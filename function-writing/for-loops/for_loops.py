"""
For Loop Exercises - Complete the functions below
Run this file with: python topic.py
Or work interactively with: python3 -i topic.py
"""

# Exercise 1: Basic For Loops
def count_to_n(n):
    """Print numbers from 1 to n."""
    # Your code here
    pass

def sum_first_n(n):
    """Return the sum of numbers from 1 to n."""
    # Your code here
    pass

def print_list_items(items):
    """Print each item in the list on a separate line."""
    # Your code here
    pass

# Exercise 2: Range with Different Steps
def count_by_twos(start, end):
    """Return a list of numbers from start to end, counting by 2s."""
    # Your code here
    pass

def countdown(start):
    """Print numbers counting down from start to 1."""
    # Your code here
    pass

def multiples_of_three(limit):
    """Return list of multiples of 3 up to limit."""
    # Your code here
    pass

# Exercise 3: List Processing
def square_all_numbers(numbers):
    """Return a new list with all numbers squared."""
    # Your code here
    pass

def find_longest_string(strings):
    """Return the longest string in the list."""
    # Your code here
    pass

def count_positive_numbers(numbers):
    """Count how many positive numbers are in the list."""
    # Your code here
    pass

# Exercise 4: String Processing
def count_vowels_in_string(text):
    """Count total vowels (a, e, i, o, u) in the string."""
    # Your code here
    pass

def reverse_words(sentence):
    """Return sentence with each word reversed."""
    # Your code here
    pass

def create_acronym(phrase):
    """Create acronym from first letter of each word."""
    # Your code here
    pass

# Exercise 5: Enumerate and Index
def find_all_positions(items, target):
    """Return list of all indices where target appears."""
    # Your code here
    pass

def number_list_items(items):
    """Return list of strings: '1. item1', '2. item2', etc."""
    # Your code here
    pass

def swap_pairs(items):
    """Swap adjacent pairs in the list. If odd length, last item stays."""
    # Your code here
    pass

# Exercise 6: Nested Loops
def multiplication_table(size):
    """Return 2D list representing multiplication table."""
    # Your code here
    pass

def find_common_elements(list1, list2):
    """Return list of elements that appear in both lists."""
    # Your code here
    pass

def flatten_2d_list(matrix):
    """Convert 2D list to 1D list."""
    # Your code here
    pass

# Exercise 7: List Comprehensions
def even_squares(n):
    """Return list of squares of even numbers from 0 to n."""
    # Your code here using list comprehension
    pass

def filter_long_words(words, min_length):
    """Return words that are at least min_length long."""
    # Your code here using list comprehension
    pass

def create_coordinate_pairs(x_list, y_list):
    """Create list of (x, y) tuples from two lists."""
    # Your code here
    pass

# Exercise 8: Dictionary Processing
def count_word_lengths(words):
    """Return dictionary mapping each word to its length."""
    # Your code here
    pass

def group_by_first_letter(words):
    """Return dictionary grouping words by their first letter."""
    # Your code here
    pass

def invert_dictionary(original_dict):
    """Return dictionary with keys and values swapped."""
    # Your code here
    pass

def run_tests():
    """Test all the functions to verify they work correctly."""
    print("Testing Basic For Loops:")
    print("count_to_n(5):")
    count_to_n(5)  # Should print 1, 2, 3, 4, 5
    print(f"sum_first_n(5): {sum_first_n(5)}")  # Should print 15
    print("print_list_items(['a', 'b', 'c']):")
    print_list_items(['a', 'b', 'c'])  # Should print a, b, c on separate lines

    print("\nTesting Range with Steps:")
    print(f"count_by_twos(2, 10): {count_by_twos(2, 10)}")  # Should print [2, 4, 6, 8, 10]
    print("countdown(5):")
    countdown(5)  # Should print 5, 4, 3, 2, 1
    print(f"multiples_of_three(15): {multiples_of_three(15)}")  # Should print [3, 6, 9, 12, 15]

    print("\nTesting List Processing:")
    print(f"square_all_numbers([1, 2, 3, 4]): {square_all_numbers([1, 2, 3, 4])}")  # Should print [1, 4, 9, 16]
    print(f"find_longest_string(['hi', 'hello', 'hey']): {find_longest_string(['hi', 'hello', 'hey'])}")  # Should print 'hello'
    print(f"count_positive_numbers([-1, 2, -3, 4, 0]): {count_positive_numbers([-1, 2, -3, 4, 0])}")  # Should print 2

    print("\nTesting String Processing:")
    print(f"count_vowels_in_string('hello world'): {count_vowels_in_string('hello world')}")  # Should print 3
    print(f"reverse_words('hello world'): {reverse_words('hello world')}")  # Should print 'olleh dlrow'
    print(f"create_acronym('As Soon As Possible'): {create_acronym('As Soon As Possible')}")  # Should print 'ASAP'

    print("\nTesting Enumerate and Index:")
    print(f"find_all_positions([1, 2, 1, 3, 1], 1): {find_all_positions([1, 2, 1, 3, 1], 1)}")  # Should print [0, 2, 4]
    print(f"number_list_items(['apple', 'banana']): {number_list_items(['apple', 'banana'])}")  # Should print ['1. apple', '2. banana']
    print(f"swap_pairs([1, 2, 3, 4, 5]): {swap_pairs([1, 2, 3, 4, 5])}")  # Should print [2, 1, 4, 3, 5]

    print("\nTesting Nested Loops:")
    print(f"multiplication_table(3): {multiplication_table(3)}")  # Should print 3x3 multiplication table
    print(f"find_common_elements([1, 2, 3], [2, 3, 4]): {find_common_elements([1, 2, 3], [2, 3, 4])}")  # Should print [2, 3]
    print(f"flatten_2d_list([[1, 2], [3, 4]]): {flatten_2d_list([[1, 2], [3, 4]])}")  # Should print [1, 2, 3, 4]

    print("\nTesting List Comprehensions:")
    print(f"even_squares(10): {even_squares(10)}")  # Should print [0, 4, 16, 36, 64, 100]
    print(f"filter_long_words(['hi', 'hello', 'hey'], 4): {filter_long_words(['hi', 'hello', 'hey'], 4)}")  # Should print ['hello']
    print(f"create_coordinate_pairs([1, 2], ['a', 'b']): {create_coordinate_pairs([1, 2], ['a', 'b'])}")  # Should print [(1, 'a'), (2, 'b')]

    print("\nTesting Dictionary Processing:")
    print(f"count_word_lengths(['hi', 'hello']): {count_word_lengths(['hi', 'hello'])}")  # Should print {'hi': 2, 'hello': 5}
    print(f"group_by_first_letter(['apple', 'banana', 'apricot']): {group_by_first_letter(['apple', 'banana', 'apricot'])}")
    print(f"invert_dictionary({{'a': 1, 'b': 2}}): {invert_dictionary({'a': 1, 'b': 2})}")  # Should print {1: 'a', 2: 'b'}

if __name__ == "__main__":
    print("Python For Loop Exercises")
    print("=" * 40)
    print("Complete the functions above, then run this file to test them.")
    print("Uncomment the line below when you're ready to test:")
    print()
    # run_tests()  # Uncomment this line to run tests