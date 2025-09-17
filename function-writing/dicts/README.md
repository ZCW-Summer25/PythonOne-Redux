# Dictionary Exercises

This directory contains exercises to help you practice working with Python dictionaries. Dictionaries are Python's mapping data structure, providing key-value pairs that enable fast lookups and organized data storage.

## Setup
1. Open your terminal/command prompt
2. Navigate to this directory
3. Run the exercises: `python dictionaries.py`
4. Or work interactively: `python3 -i dictionaries.py`

## Exercises

### Exercise 1: Basic Dictionary Operations
Write a function `create_dict(keys, values)` that creates a dictionary from two lists.
Write a function `get_dict_size(dictionary)` that returns the number of key-value pairs.
Write a function `add_entry(dictionary, key, value)` that adds a new key-value pair.

### Exercise 2: Dictionary Access and Modification
Write a function `get_value(dictionary, key)` that returns the value for a key, or None if not found.
Write a function `get_value_with_default(dictionary, key, default)` that returns value or default.
Write a function `update_value(dictionary, key, new_value)` that updates an existing key's value.

### Exercise 3: Dictionary Key Operations
Write a function `has_key(dictionary, key)` that checks if a key exists in the dictionary.
Write a function `get_all_keys(dictionary)` that returns a list of all keys.
Write a function `get_all_values(dictionary)` that returns a list of all values.
Write a function `get_all_items(dictionary)` that returns a list of (key, value) tuples.

### Exercise 4: Dictionary Filtering and Searching
Write a function `filter_by_value_type(dictionary, value_type)` that filters entries by value type.
Write a function `filter_by_key_length(dictionary, min_length)` that filters by key length.
Write a function `find_key_by_value(dictionary, target_value)` that finds first key with target value.
Write a function `count_value_occurrences(dictionary, target_value)` that counts how many keys have the target value.

### Exercise 5: Dictionary Transformation
Write a function `invert_dictionary(dictionary)` that swaps keys and values.
Write a function `uppercase_keys(dictionary)` that converts all string keys to uppercase.
Write a function `multiply_numeric_values(dictionary, multiplier)` that multiplies numeric values.
Write a function `map_values(dictionary, function)` that applies a function to all values.

### Exercise 6: Dictionary Merging and Combination
Write a function `merge_dictionaries(dict1, dict2)` that combines two dictionaries.
Write a function `merge_with_preference(dict1, dict2, prefer_first)` that merges with preference for conflicting keys.
Write a function `combine_values(dict1, dict2)` that adds values for matching keys.
Write a function `dictionary_difference(dict1, dict2)` that returns keys only in dict1.

### Exercise 7: Nested Dictionaries
Write a function `get_nested_value(nested_dict, keys_path)` that gets value from nested structure.
Write a function `set_nested_value(nested_dict, keys_path, value)` that sets value in nested structure.
Write a function `flatten_dictionary(nested_dict)` that flattens nested dict using dot notation.
Write a function `group_by_category(items)` that groups list of dicts by a category field.

### Exercise 8: Dictionary Statistics
Write a function `most_common_value(dictionary)` that finds the most frequent value.
Write a function `key_with_max_value(dictionary)` that finds key with the largest value.
Write a function `key_with_min_value(dictionary)` that finds key with the smallest value.
Write a function `average_of_numeric_values(dictionary)` that calculates average of numeric values.

### Exercise 9: Advanced Dictionary Operations
Write a function `create_lookup_table(items, key_field)` that creates dict from list of objects.
Write a function `dictionary_to_sorted_list(dictionary, by_key)` that converts to sorted list.
Write a function `count_character_frequency(text)` that counts character occurrences in text.
Write a function `create_index(words)` that creates an index mapping words to their positions.

## Testing Your Code
```python
# Example tests
print(create_dict(['a', 'b'], [1, 2]))                    # Should return {'a': 1, 'b': 2}
print(get_value({'a': 1, 'b': 2}, 'a'))                   # Should return 1
print(has_key({'a': 1, 'b': 2}, 'c'))                     # Should return False
print(invert_dictionary({'a': 1, 'b': 2}))                # Should return {1: 'a', 2: 'b'}
print(merge_dictionaries({'a': 1}, {'b': 2}))             # Should return {'a': 1, 'b': 2}
print(get_nested_value({'a': {'b': 3}}, ['a', 'b']))      # Should return 3
print(most_common_value({'a': 1, 'b': 1, 'c': 2}))       # Should return 1
print(count_character_frequency('hello'))                  # Should return {'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

## Python Dictionary Features
- **Fast lookups**: O(1) average case for key access
- **Flexible keys**: Any immutable type (strings, numbers, tuples)
- **Mixed value types**: Can store any type as values
- **Ordered**: Since Python 3.7, maintains insertion order
- **Dictionary comprehensions**: {k: v for k, v in items if condition}
- **Unpacking**: func(**dict) passes key-value pairs as keyword arguments
- **get() method**: Safe access with default values
- **setdefault()**: Set value only if key doesn't exist

## Tips
- Use `dict.get(key, default)` for safe key access
- Use `dict.setdefault(key, default)` to initialize missing keys
- Use `dict.keys()`, `dict.values()`, `dict.items()` for iteration
- Dictionary comprehensions: `{k: v for k, v in items}`
- Use `dict.update()` to merge dictionaries
- Use `**dict` to unpack as keyword arguments
- Keys must be immutable (strings, numbers, tuples)
- Use `collections.defaultdict` for automatic default values
- Use `collections.Counter` for counting occurrences