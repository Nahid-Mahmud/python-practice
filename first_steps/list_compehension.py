# List comprehension = A concise way to create lists in Python.
#                      Compact and easier to read than traditional loops.
#
# Syntax:
#   Basic:      [expression for value in iterable]
#   Filtered:   [expression for value in iterable if condition]
#   If / Else:  [expr_true if condition else expr_false for value in iterable]

# --- 1. Traditional loop vs. List comprehension ---
# Traditional for loop:
# doubles_loop = []
# for x in range(1, 10):
#     doubles_loop.append(x * 2)

# Same result with a list comprehension:
# doubles = [x * 2 for x in range(1, 10)]

# print("1.2 Basic transformation:")
# print(f"  Loop:          {doubles_loop}")
# print(f"  Comprehension: {doubles}\n")

# --- 2. More math expressions ---
# triples = [y * 3 for y in range(1, 11)]
# squares = [z * z for z in range(1, 11)]

# print("2. Triples and squares:")
# print(f"  Triples: {triples}")
# print(f"  Squares: {squares}\n")

# --- 3. Working with strings ---
# fruits = ["apple", "orange", "banana", "coconut"]
# uppercase_fruits = [fruit.upper() for fruit in fruits]
# first_chars = [fruit[0] for fruit in fruits]

# print("3. Strings:")
# print(f"  Uppercase:   {uppercase_fruits}")
# print(f"  First chars: {first_chars}\n")

# --- 4. Filtering with 'if' (goes at the end) ---
# Only elements where the condition is True are included.
# numbers = [1, -2, 3, -4, 5, -6, 8, -7]
# positive_nums = [num for num in numbers if num >= 0]
# negative_nums = [num for num in numbers if num < 0]
# even_nums = [num for num in numbers if num % 2 == 0]
# odd_nums = [num for num in numbers if num % 2 != 0]

# print("4. Filtering with 'if':")
# print(f"  Positives: {positive_nums}")
# print(f"  Negatives: {negative_nums}")
# print(f"  Evens:     {even_nums}")
# print(f"  Odds:      {odd_nums}\n")

# --- 5. Transforming with 'if / else' (goes before 'for') ---
# Every element is kept, but its output value depends on the condition.
grades = [85, 42, 79, 90, 56, 61, 30]
results = ["Pass" if grade >= 60 else "Fail" for grade in grades]

# print("5. Conditional expression ('if / else'):")
print(f"  Grades:  {grades}")
print(f"  Results: {results}")
