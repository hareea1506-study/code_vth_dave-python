"""

What are data types?
Just like in real life, Python works with different kinds of information. You can’t add someone’s name to their age - they’re different types of data.
Python has four main data types you’ll use constantly:
Numbers for counting and calculations
Text for words and messages
True/False for decisions
Each type has its own rules and abilities. Let’s explore them.

"""

# Why we need data types
# Python needs to know what type of data you’re working with:


# Numbers can do math
total = 10 + 5  # 15

# Strings combine differently  
name = "Hello" + "World"  # "HelloWorld"

# Can't mix without converting
age = "25" + 5  # Error!
age = int("25") + 5  # 30 (converted string to number)




"""
Checking types
You can always check what type something is with type():
"""


# Check different types
print(type(42))          # <class 'int'>
print(type(3.14))        # <class 'float'>
print(type("Hello"))     # <class 'str'>
print(type(True))        # <class 'bool'>

# Check variables
age = 25
name = "Alice"
print(type(age))         # <class 'int'>
print(type(name))        # <class 'str'>



#    -- Numbers.   :: Working with integers and decimals​
# Two types of numbers

# Python has two ways to store numbers:

# Integers - Whole numbers without decimals
age = 25
score = -10


# Floats - Numbers with decimal points
price = 19.99
temperature = -5.5
pi = 3.14159





"""
Basic math operations
Numbers work just like a calculator:
"""

# Addition and subtraction
total = 10 + 5     # 15
change = 20 - 7    # 13

# Multiplication and division
area = 6 * 4       # 24
half = 10 / 2      # 5.0 (always returns float)

# Powers
squared = 5 ** 2   # 25
cubed = 2 ** 3     # 8




"""
Integer vs float division
Division has two forms:
"""
# Regular division (always float)
result = 10 / 3    # 3.333...

# Integer division (rounds down)
result = 10 // 3   # 3



million = 1_000_000  # Python style