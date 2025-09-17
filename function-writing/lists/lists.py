"""
List Exercises - Complete the functions below
Run this file with: python topic.py
Or work interactively with: python3 -i topic.py
"""

# Exercise 1: Basic List Operations
def create_list(size, default_value):
    """Create a list of given size with default values."""
    # Your code here
    pass

def get_list_length(items):
    """Return the length of a list."""
    # Your code here
    pass

def add_item(items, item):
    """Add an item to the end of a list and return the modified list."""
    # Your code here
    pass

# Exercise 2: List Access and Modification
def get_first_item(items):
    """Return the first item, or None if empty."""
    # Your code here
    pass

def get_last_item(items):
    """Return the last item, or None if empty."""
    # Your code here
    pass

def replace_item(items, index, new_item):
    """Replace item at index with new_item. Return modified list."""
    # Your code here
    pass

# Exercise 3: List Searching
def find_item(items, target):
    """Return the index of target, -1 if not found."""
    # Your code here
    pass

def contains_item(items, target):
    """Return True if target is in the list."""
    # Your code here
    pass

def count_occurrences(items, target):
    """Count how many times target appears in the list."""
    # Your code here
    pass

# Exercise 4: List Statistics
def find_maximum(numbers):
    """Find the largest number in a list."""
    # Your code here
    pass

def find_minimum(numbers):
    """Find the smallest number in a list."""
    # Your code here
    pass

def calculate_sum(numbers):
    """Calculate the sum of all numbers."""
    # Your code here
    pass

def calculate_average(numbers):
    """Calculate the average as a float."""
    # Your code here
    pass

# Exercise 5: List Filtering and Transformation
def filter_positive(numbers):
    """Return a new list with only positive numbers."""
    # Your code here
    pass

def filter_even(numbers):
    """Return a new list with only even numbers."""
    # Your code here
    pass

def square_numbers(numbers):
    """Return a new list with all numbers squared."""
    # Your code here
    pass

def filter_by_length(strings, min_length):
    """Return strings with length >= min_length."""
    # Your code here
    pass

# Exercise 6: List Sorting and Ordering
def sort_ascending(numbers):
    """Return a new sorted list (ascending order)."""
    # Your code here
    pass

def sort_descending(numbers):
    """Return a new sorted list (descending order)."""
    # Your code here
    pass

def reverse_list(items):
    """Return a new reversed list."""
    # Your code here
    pass

def sort_by_length(strings):
    """Return strings sorted by length (shortest first)."""
    # Your code here
    pass

# Exercise 7: List Combination
def combine_lists(list1, list2):
    """Combine two lists into one new list."""
    # Your code here
    pass

def merge_sorted_lists(list1, list2):
    """Merge two sorted lists into one sorted list."""
    # Your code here
    pass

def remove_duplicates(items):
    """Remove duplicates while preserving order."""
    # Your code here
    pass

def intersect_lists(list1, list2):
    """Return items that appear in both lists."""
    # Your code here
    pass

# Exercise 8: List Slicing and Chunking
def get_first_n(items, n):
    """Return the first n items."""
    # Your code here
    pass

def get_last_n(items, n):
    """Return the last n items."""
    # Your code here
    pass

def get_middle_items(items):
    """Return items excluding first and last."""
    # Your code here
    pass

def chunk_list(items, chunk_size):
    """Split list into chunks of given size."""
    # Your code here
    pass

# Exercise 9: Advanced List Operations
def flatten_nested_list(nested_list):
    """Flatten a list of lists into a single list."""
    # Your code here
    pass

def rotate_list(items, positions):
    """Rotate list left by positions."""
    # Your code here
    pass

def zip_lists(list1, list2):
    """Combine corresponding elements into tuples."""
    # Your code here
    pass

def group_by_first_letter(words):
    """Group words by their first letter. Return a dictionary."""
    # Your code here
    pass

def run_tests():
    """Test all the functions to verify they work correctly."""
    print("Testing Basic List Operations:")
    print(f"Create list of 3 zeros: {create_list(3, 0)}")                     # Should print [0, 0, 0]
    print(f"Length of [1, 2, 3]: {get_list_length([1, 2, 3])}")              # Should print 3
    test_list = [1, 2]
    add_item(test_list, 3)
    print(f"After adding 3 to [1, 2]: {test_list}")                          # Should print [1, 2, 3]

    print("\nTesting List Access:")
    print(f"First of [1, 2, 3]: {get_first_item([1, 2, 3])}")               # Should print 1
    print(f"First of []: {get_first_item([])}")                              # Should print None
    print(f"Last of [1, 2, 3]: {get_last_item([1, 2, 3])}")                 # Should print 3
    test_list = [1, 2, 3]
    replace_item(test_list, 1, 99)
    print(f"After replacing index 1 with 99: {test_list}")                   # Should print [1, 99, 3]

    print("\nTesting List Searching:")
    print(f"Find 2 in [1, 2, 3]: {find_item([1, 2, 3], 2)}")                # Should print 1
    print(f"Find 5 in [1, 2, 3]: {find_item([1, 2, 3], 5)}")                # Should print -1
    print(f"Contains 2 in [1, 2, 3]: {contains_item([1, 2, 3], 2)}")         # Should print True
    print(f"Count 2 in [1, 2, 2, 3]: {count_occurrences([1, 2, 2, 3], 2)}") # Should print 2

    print("\nTesting List Statistics:")
    numbers = [1, 5, 3, 9, 2]
    print(f"Max of {numbers}: {find_maximum(numbers)}")                      # Should print 9
    print(f"Min of {numbers}: {find_minimum(numbers)}")                      # Should print 1
    print(f"Sum of {numbers}: {calculate_sum(numbers)}")                     # Should print 20
    print(f"Average of {numbers}: {calculate_average(numbers)}")             # Should print 4.0

    print("\nTesting List Filtering:")
    print(f"Positive from [-1, 2, -3, 4]: {filter_positive([-1, 2, -3, 4])}")  # Should print [2, 4]
    print(f"Even from [1, 2, 3, 4, 5]: {filter_even([1, 2, 3, 4, 5])}")        # Should print [2, 4]
    print(f"Squares of [1, 2, 3]: {square_numbers([1, 2, 3])}")                 # Should print [1, 4, 9]
    print(f"Length >= 4 from ['hi', 'hello']: {filter_by_length(['hi', 'hello'], 4)}")  # Should print ['hello']

    print("\nTesting List Sorting:")
    print(f"Sort [3, 1, 4, 1, 5]: {sort_ascending([3, 1, 4, 1, 5])}")       # Should print [1, 1, 3, 4, 5]
    print(f"Sort desc [3, 1, 4]: {sort_descending([3, 1, 4])}")             # Should print [4, 3, 1]
    print(f"Reverse [1, 2, 3]: {reverse_list([1, 2, 3])}")                  # Should print [3, 2, 1]
    print(f"Sort by length ['hi', 'hello', 'hey']: {sort_by_length(['hi', 'hello', 'hey'])}")  # Should print ['hi', 'hey', 'hello']

    print("\nTesting List Combination:")
    print(f"Combine [1, 2] + [3, 4]: {combine_lists([1, 2], [3, 4])}")      # Should print [1, 2, 3, 4]
    print(f"Merge sorted [1, 3] + [2, 4]: {merge_sorted_lists([1, 3], [2, 4])}")  # Should print [1, 2, 3, 4]
    print(f"Remove dupes [1, 2, 2, 3]: {remove_duplicates([1, 2, 2, 3])}")  # Should print [1, 2, 3]
    print(f"Intersect [1, 2, 3] & [2, 3, 4]: {intersect_lists([1, 2, 3], [2, 3, 4])}")  # Should print [2, 3]

    print("\nTesting List Slicing:")
    test_list = [1, 2, 3, 4, 5]
    print(f"First 3 of {test_list}: {get_first_n(test_list, 3)}")            # Should print [1, 2, 3]
    print(f"Last 2 of {test_list}: {get_last_n(test_list, 2)}")              # Should print [4, 5]
    print(f"Middle of {test_list}: {get_middle_items(test_list)}")            # Should print [2, 3, 4]
    print(f"Chunks of 2 from {test_list}: {chunk_list(test_list, 2)}")       # Should print [[1, 2], [3, 4], [5]]

    print("\nTesting Advanced Operations:")
    print(f"Flatten [[1, 2], [3, 4]]: {flatten_nested_list([[1, 2], [3, 4]])}")  # Should print [1, 2, 3, 4]
    print(f"Rotate [1, 2, 3, 4] by 2: {rotate_list([1, 2, 3, 4], 2)}")      # Should print [3, 4, 1, 2]
    print(f"Zip [1, 2] + ['a', 'b']: {zip_lists([1, 2], ['a', 'b'])}")      # Should print [(1, 'a'), (2, 'b')]
    print(f"Group by first letter: {group_by_first_letter(['apple', 'banana', 'apricot'])}")  # Should group by 'a' and 'b'

if __name__ == "__main__":
    print("Python List Exercises")
    print("=" * 40)
    print("Complete the functions above, then run this file to test them.")
    print("Uncomment the line below when you're ready to test:")
    print()
    # run_tests()  # Uncomment this line to run tests