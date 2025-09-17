"""
If/Elif/Else Exercises - Complete the functions below
Run this file with: python topic.py
Or work interactively with: python3 -i topic.py
"""

# Exercise 1: Basic Conditionals
def check_positive_negative(number):
    """Return 'positive', 'negative', or 'zero' based on the number."""
    # Your code here
    pass

def find_maximum_of_two(a, b):
    """Return the larger of two numbers."""
    # Your code here
    pass

def is_even_or_odd(number):
    """Return 'even' or 'odd' based on the number."""
    # Your code here
    pass

# Exercise 2: Multiple Conditions
def categorize_age(age):
    """Return age category: 'child' (0-12), 'teen' (13-19), 'adult' (20-64), 'senior' (65+)."""
    # Your code here
    pass

def grade_to_letter(score):
    """Convert numeric grade to letter: A (90+), B (80-89), C (70-79), D (60-69), F (below 60)."""
    # Your code here
    pass

def weather_advice(temperature):
    """Return clothing advice based on temperature in Fahrenheit."""
    # Below 32: "Wear heavy coat", 32-50: "Wear jacket", 51-70: "Wear sweater", 71+: "Wear t-shirt"
    # Your code here
    pass

# Exercise 3: Compound Conditions
def can_vote(age, is_citizen):
    """Return True if person can vote (age >= 18 AND is citizen)."""
    # Your code here
    pass

def triangle_type(side1, side2, side3):
    """Return triangle type: 'equilateral', 'isosceles', 'scalene', or 'invalid'."""
    # Your code here
    pass

def login_status(username, password, is_active):
    """Return login result based on credentials and account status."""
    # Return 'success', 'invalid credentials', 'account inactive', or 'missing info'
    # Your code here
    pass

# Exercise 4: Advanced Logic
def calculate_shipping(weight, distance, is_express):
    """Calculate shipping cost based on weight, distance, and express option."""
    # Base rate: $5, add $1 per pound, add $0.50 per 100 miles, express adds 50%
    # Your code here
    pass

def determine_tax_bracket(income, filing_status):
    """Determine tax bracket based on income and filing status."""
    # Single: 0-9875 (10%), 9876-40125 (12%), 40126+ (22%)
    # Married: 0-19750 (10%), 19751-80250 (12%), 80251+ (22%)
    # Your code here
    pass

def password_strength(password):
    """Rate password strength: 'weak', 'medium', 'strong'."""
    # Strong: 8+ chars, has upper, lower, digit, special char
    # Medium: 6+ chars, meets 2-3 criteria
    # Weak: everything else
    # Your code here
    pass

def run_tests():
    """Test all the functions to verify they work correctly."""
    print("Testing Basic Conditionals:")
    print(f"check_positive_negative(5): {check_positive_negative(5)}")      # Should print 'positive'
    print(f"check_positive_negative(-3): {check_positive_negative(-3)}")    # Should print 'negative'
    print(f"check_positive_negative(0): {check_positive_negative(0)}")      # Should print 'zero'
    
    print(f"find_maximum_of_two(5, 3): {find_maximum_of_two(5, 3)}")       # Should print 5
    print(f"is_even_or_odd(4): {is_even_or_odd(4)}")                       # Should print 'even'
    print(f"is_even_or_odd(7): {is_even_or_odd(7)}")                       # Should print 'odd'

    print("\nTesting Multiple Conditions:")
    print(f"categorize_age(8): {categorize_age(8)}")                       # Should print 'child'
    print(f"categorize_age(16): {categorize_age(16)}")                     # Should print 'teen'
    print(f"categorize_age(30): {categorize_age(30)}")                     # Should print 'adult'
    print(f"categorize_age(70): {categorize_age(70)}")                     # Should print 'senior'
    
    print(f"grade_to_letter(95): {grade_to_letter(95)}")                   # Should print 'A'
    print(f"grade_to_letter(85): {grade_to_letter(85)}")                   # Should print 'B'
    print(f"grade_to_letter(55): {grade_to_letter(55)}")                   # Should print 'F'

    print("\nTesting Compound Conditions:")
    print(f"can_vote(19, True): {can_vote(19, True)}")                     # Should print True
    print(f"can_vote(17, True): {can_vote(17, True)}")                     # Should print False
    print(f"can_vote(20, False): {can_vote(20, False)}")                   # Should print False
    
    print(f"triangle_type(3, 3, 3): {triangle_type(3, 3, 3)}")             # Should print 'equilateral'
    print(f"triangle_type(3, 3, 4): {triangle_type(3, 3, 4)}")             # Should print 'isosceles'
    print(f"triangle_type(3, 4, 5): {triangle_type(3, 4, 5)}")             # Should print 'scalene'

if __name__ == "__main__":
    print("Python If/Elif/Else Exercises")
    print("=" * 40)
    print("Complete the functions above, then run this file to test them.")
    print("Uncomment the line below when you're ready to test:")
    print()
    # run_tests()  # Uncomment this line to run tests