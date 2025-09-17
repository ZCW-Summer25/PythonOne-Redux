# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a Python fundamentals learning repository with structured exercises organized into two main areas:

- **function-writing/**: Core Python concepts and data types (int, bool, strings, lists, loops, conditionals)
- **python-org/**: Object-oriented programming concepts (classes, objects, methods, composition)

Each topic contains:
- Python exercise file named after the topic (e.g., `lists.py`, `booleans.py`, `classes.py`)
- `README.md`: Detailed exercise instructions
- `NOTES.md`: Comprehensive explanations and examples

## Common Development Commands

### Running Exercises
```bash
# Run a topic file directly
python <filename>.py  # e.g., python lists.py, python booleans.py, python classes.py

# Interactive mode for testing and experimentation
python3 -i <filename>.py  # e.g., python3 -i lists.py
```

### Python Version
- Requires Python 3.8+
- No external dependencies or package management files

## Code Architecture

### Exercise Structure
- Each Python file contains incomplete functions/classes with docstrings
- Students fill in implementations between `# Your code here` and `pass` statements
- Files are designed to be run directly or loaded interactively

### Learning Progression
1. **function-writing/** topics build fundamental skills:
   - Data types (int, bool, float, strings, lists)
   - Control flow (if/elif/else, while, for loops)
   - Object references and mutability concepts

2. **python-org/** topics focus on organization:
   - Class definition and instantiation
   - Instance methods and the `self` parameter
   - Function parameters and return values
   - Object composition and nesting

### Code Style
- Follows PEP 8 style guidelines
- Emphasizes Pythonic idioms (list comprehensions, f-strings, enumerate, zip)
- Includes comprehensive docstrings for all exercises
- Uses `pass` placeholders for incomplete implementations

## Development Notes

- No test framework - exercises are designed for direct execution and REPL interaction
- No linting/formatting tools configured - relies on manual PEP 8 adherence
- Educational codebase focused on learning fundamentals rather than production patterns