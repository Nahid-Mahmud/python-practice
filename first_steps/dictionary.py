# dictionary = a collection of {key: value} pairs
#              ordered (Python 3.7+), changeable (mutable), no duplicate keys

student = {
    "name": "Nahid",
    "age": 22,
    "skills": ["Python", "Git"],
}

print(f"Initial dict: {student}")
print(f"Name via []:  {student['name']}")
print(f"Key check:    {'name' in student}")
print(f"Length:       {len(student)}\n")

# --- 1. get(key, default=None) ---
# Safely get a value without raising KeyError if the key is missing
print("1. get():")
print(f"  age: {student.get('age')}")
print(f"  gpa: {student.get('gpa')}")
print(f"  gpa (default 0.0): {student.get('gpa', 0.0)}\n")

# --- 2. keys(), 3. values(), 4. items() ---
# Dynamic views of keys, values, and (key, value) pairs
print("2-4. keys(), values(), items():")
print(f"  keys:   {list(student.keys())}")
print(f"  values: {list(student.values())}")
print("  items:")
for key, value in student.items():
    print(f"    {key}: {value}")
print()

# --- 5. setdefault(key, default=None) ---
# Returns value if key exists; otherwise inserts key: default and returns default
print("5. setdefault():")
print(f"  existing 'name': {student.setdefault('name', 'Guest')}")
print(f"  missing 'city':  {student.setdefault('city', 'Dhaka')}")
print(f"  after setdefault: {student}\n")

# --- 6. update(other) ---
# Adds new pairs and overwrites existing keys; returns None
print("6. update():")
student.update({"age": 23, "active": True})
print(f"  after update: {student}\n")

# --- 7. pop(key, default=...) ---
# Removes key and returns its value (returns default if given, else KeyError)
print("7. pop():")
removed_city = student.pop("city")
missing_val = student.pop("country", "Unknown")
print(f"  popped 'city':    {removed_city}")
print(f"  popped 'country': {missing_val}")
print(f"  after pop:        {student}\n")

# --- 8. popitem() ---
# Removes and returns the last inserted (key, value) pair (LIFO)
print("8. popitem():")
last_item = student.popitem()
print(f"  popped item:   {last_item}")
print(f"  after popitem: {student}\n")

# --- 9. copy() ---
# Returns a shallow copy (nested mutable objects like lists are still shared)
print("9. copy():")
student_copy = student.copy()
student_copy["age"] = 99
print(f"  original age: {student['age']}")
print(f"  copy age:     {student_copy['age']}\n")

# --- 10. fromkeys(iterable, value=None) ---
# Creates a new dict from an iterable of keys, all sharing the initial value
# Note: for mutable defaults like [], use {k: [] for k in keys} instead
print("10. fromkeys():")
subjects = ["math", "physics", "cs"]
scores = dict.fromkeys(subjects, 0)
print(f"  scores: {scores}\n")

# --- 11. clear() ---
# Removes all items from the dictionary
print("11. clear():")
student_copy.clear()
print(f"  cleared copy: {student_copy}")
