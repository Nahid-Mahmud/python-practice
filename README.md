# 🐍 Python Practice

A collection of small scripts and mini-challenges documenting my journey learning Python—from basic input/output to OOP, file handling, API calls, and multithreading.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-TODO-lightgrey)

> TODO: Add a `LICENSE` file and update the license badge above once you choose one (e.g., MIT).

---

## 📖 About

I created this repository to practice Python one concept at a time. Each folder focuses on a different topic, with short, runnable scripts and comments explaining how things work. I'm still learning, so the code is simple, honest, and meant for hands-on experimentation.

---

## ✨ Features

- **Core Python basics**: user input, f-strings, format specifiers, slicing, string methods, loops, `match-case`, and list comprehensions.
- **Dictionaries & data handling**: step-by-step demos of 11 dictionary methods (`get`, `keys`, `values`, `items`, `setdefault`, `update`, `pop`, `popitem`, `copy`, `fromkeys`, `clear`).
- **Mini-challenges**:
  - Rectangle area calculator (`area_of_a_rect.py`)
  - Odd/even checker (`odd_even.py`)
  - Compound interest calculator with input validation (`compound_interest.py`)
  - Username validator (`validate_user_input.py`)
  - Number range loop validator (`exit_while_q_entered.py`)
  - Menu-based shopping cart using a dictionary (`shopping_cart_using_dictionary.py`)
  - Simple substitution cipher for encryption and decryption (`encription.py`)
- **Object-Oriented Programming (OOP)**: classes, inheritance (single, multiple, multilevel), `super()`, abstract classes, polymorphism, duck typing, class methods, static methods, and decorators.
- **File I/O & Dates**: path detection, writing `.txt` files, appending `.json` files, and working with `datetime`.
- **APIs & Multithreading**: fetching Pokémon data from PokéAPI using `requests` and running concurrent tasks with `threading.Thread`.

---

## 🧠 What I Learned

### Concepts Overview

| Topic | Concepts Practiced | Example File(s) |
| --- | --- | --- |
| **Basics & Strings** | Variables, `input()`, `print()`, f-strings, type casting, format specifiers, slicing/reversing, string methods | `main.py`, `format_specifiers.py`, `indexing.py`, `reverse_string.py`, `string_methods.py` |
| **Control Flow & Loops** | `if`/`elif`/`else`, ternary expressions, `match-case`, `for` loops (`range`, `break`, `continue`), `while` loops | `conditions.py`, `odd_even.py`, `match_case.py`, `for_loop.py`, `while_loop.py` |
| **Data Structures** | Lists, dictionaries & dict methods, list comprehensions (with `if`/`else`) | `dictionary.py`, `list_compehension.py`, `shopping_cart_using_dictionary.py` |
| **Functions & Errors** | Functions & return values, default arguments, type hints, `try`/`except`/`finally`, decorators (`*args`, `**kwargs`) | `functions.py`, `default_args.py`, `exceptions.py`, `decorators.py` |
| **OOP** | Classes & `__init__`, class vs. instance variables, single/multiple/multilevel inheritance, `super()`, ABC & polymorphism, duck typing, `@classmethod`, `@staticmethod` | `car.py`, `student.py`, `inheritense.py`, `multiple_inheritense.py`, `multilevel_inheritense.py`, `super.py`, `polymorphism.py`, `duck_typing.py`, `class_methods.py`, `static_methods.py` |
| **Files & Standard Library** | `os.path`, `os.makedirs`, `with open(...)`, `json.dump`, `datetime`, `math`, `random`, `string`, `help()` | `file_detection.py`, `writing_files.py`, `write_json_file.py`, `date_time.py`, `poridhi.py`, `encription.py`, `modules.py` |
| **APIs & Concurrency** | HTTP GET requests & JSON responses (`requests`), threads (`threading.Thread`, `start()`, `join()`), `time.sleep()` | `data_fetching.py`, `multithreading.py` |

### Key Code Snippets

**List comprehension with `if / else`** — from `first_steps/list_compehension.py`:

```python
grades = [85, 42, 79, 90, 56, 61, 30]
results = ["Pass" if grade >= 60 else "Fail" for grade in grades]
```

**Exception handling** — from `first_steps/exceptions.py`:

```python
def divide_numbers(numerator, denominator):
    try:
        result = numerator / denominator
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("You can't divide by zero!")
    except TypeError:
        print("Enter only numbers!")
    except Exception:
        print("Something went wrong!")
    finally:
        print("Cleanup complete.\n")
```

**Class methods tracking shared state** — from `oop/class_methods.py`:

```python
class Student:
    count = 0
    total_gpa = 0

    def __init__(self, name: str, gpa: float):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    @classmethod
    def get_average_gpa(cls) -> str:
        if cls.count == 0:
            return "Average gpa: 0"
        return f"Average gpa: {cls.total_gpa / cls.count:.2f}"
```

**Polymorphism with abstract base classes** — from `oop/polymorphism.py`:

```python
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2
```

**Decorators stacking behavior** — from `oop/decorators.py`:

```python
@add_sprinkles
@add_fudge
def get_ice_cream(flavor):
    print(f"Here is your {flavor} ice cream 🍧")
```

**Fetching data from an API** — from `data_fetching/data_fetching.py`:

```python
import requests

baseUrl = "https://pokeapi.co/api/v2/pokemon"


def get_pokemon_info(number: int):
    url = f"{baseUrl}/{number}"
    response = requests.get(url)
    print(response.json())
```

**Running tasks concurrently with threads** — from `multithreding/multithreading.py`:

```python
chrore1 = threading.Thread(target=walk_dog)
chrore1.start()

chrore2 = threading.Thread(target=take_out_trash)
chrore2.start()

chrore3 = threading.Thread(target=get_mail)
chrore3.start()

chrore1.join()
chrore2.join()
chrore3.join()
```

---

## 📁 Project Structure

```text
python-practice/
├── README.md
├── chalenges/
│   ├── area_of_a_rect.py               # Calculates area of a rectangle from user input
│   ├── compound_interest.py            # Compound interest calculator with input loops
│   ├── encription.py                   # Random substitution cipher (encrypt & decrypt)
│   ├── exit_while_q_entered.py         # Loops until a number between 1 and 10 is entered
│   ├── odd_even.py                     # Checks if a number is EVEN or ODD
│   ├── shopping_cart_using_dictionary.py # Menu-driven cart totaling items from a dict
│   └── validate_user_input.py          # Checks username length, spaces, and letters only
├── data_fetching/
│   └── data_fetching.py                # Fetches Pokémon #86 JSON from PokéAPI via requests
├── datetimes/
│   └── date_time.py                    # Practices datetime.date, today(), and now()
├── files/
│   ├── file_detection.py               # Checks if a path exists and is a file or folder
│   ├── write_json_file.py              # Appends a dict as JSON to output/output.json
│   └── writing_files.py                # Writes "I Love Python!" to output/output.txt
├── first_steps/
│   ├── conditions.py                   # Age check using if / elif / else
│   ├── default_args.py                 # Net price function with default arguments
│   ├── dictionary.py                   # Demonstrates 11 Python dictionary methods
│   ├── exceptions.py                   # try / except / finally examples
│   ├── for_loop.py                     # for loop with range(), break, and continue
│   ├── format_specifiers.py            # f-string alignment, padding, and number formatting
│   ├── functions.py                    # Function that capitalizes and returns a full name
│   ├── indexing.py                     # String slicing with a step value
│   ├── list_compehension.py            # List comprehension filtering pass/fail grades
│   ├── main.py                         # Basic input, type casting, and age calculation
│   ├── match_case.py                   # Compares if/elif/else with match-case
│   ├── modules.py                      # Inspects the "jwt" module using help()
│   ├── poridhi.py                      # Calculates circle circumference (2 * pi * r)
│   ├── reverse_string.py               # Reverses a string using [::-1]
│   ├── string_methods.py               # Prints str documentation using help(str)
│   └── while_loop.py                   # Repeats input prompt while age <= 0
├── multithreding/
│   └── multithreading.py               # Runs 3 simulated chores concurrently with threads
├── oop/
│   ├── car.py                          # Car class with drive, stop, and describe methods
│   ├── class_methods.py                # Student class using @classmethod for totals/average
│   ├── decorators.py                   # Stacked decorators wrapping get_ice_cream()
│   ├── duck_typing.py                  # Polymorphism via shared attributes/methods
│   ├── inheritense.py                  # Animal -> Dog, Cat, Mouse single inheritance
│   ├── main.py                         # Instantiates and describes Car objects
│   ├── multilevel_inheritense.py       # Animal -> Mammal -> Dog inheritance chain
│   ├── multiple_inheritense.py         # Fish inheriting from Pray and Predator
│   ├── polymorphism.py                 # Abstract Shape class with area() implementations
│   ├── static_methods.py               # Employee class with @staticmethod validation
│   ├── student.py                      # Class variables vs. instance variables
│   └── super.py                        # Calling parent __init__ and methods with super()
└── output/
    ├── output.json                     # Sample JSON generated by files/write_json_file.py
    └── output.txt                      # Sample text generated by files/writing_files.py
```

---

## ⚙️ Installation

1. **Clone the repository**

   ```bash
   git clone git@github.com:Nahid-Mahmud/python-practice.git
   cd python-practice
   ```

2. **Create and activate a virtual environment** (recommended)

   ```bash
   python3 -m venv venv
   source venv/bin/activate      # On Linux/macOS
   # venv\Scripts\activate       # On Windows
   ```

3. **Install dependencies**

   Most scripts use only the Python standard library (Python 3.10+ is required for `match-case` in `first_steps/match_case.py`; tested locally with Python 3.12.3).

   For `data_fetching/data_fetching.py`, install `requests`:

   ```bash
   pip install requests
   ```

   > TODO: Add a `requirements.txt` file (e.g., listing `requests`, and `PyJWT` if you plan to inspect `jwt` in `first_steps/modules.py`).

---

## ▶️ Usage

Run any script directly with `python3`.

```bash
# Example: list comprehensions
python3 first_steps/list_compehension.py

# Example: OOP class methods
python3 oop/class_methods.py

# Example: OOP polymorphism
python3 oop/polymorphism.py

# Example: fetch Pokémon data from PokéAPI (requires internet + requests)
python3 data_fetching/data_fetching.py

# Example: multithreading demo
python3 multithreding/multithreading.py
```

### Sample Output

`python3 first_steps/list_compehension.py`:

```text
  Grades:  [85, 42, 79, 90, 56, 61, 30]
  Results: ['Pass', 'Fail', 'Pass', 'Pass', 'Fail', 'Pass', 'Fail']
```

`python3 oop/class_methods.py`:

```text
Spongebob 3.2
Patrick 2.0
Sandy 4.0

Total # of students: 3
Average gpa: 3.07
```

`python3 oop/polymorphism.py`:

```text
=== 1. Inheritance ===
Circle area: 50.27 cm^2
Square area: 25.00 cm^2
Triangle area: 21.00 cm^2
Pizza area: 706.86 cm^2
```

> Note: Run `oop/main.py` from inside the `oop/` folder so `from car import Car` resolves cleanly.
>
> Note: `files/writing_files.py` and `files/write_json_file.py` use the relative path `output/...`, so run them from the project root.

---

## 🧪 Examples / Screenshots

> TODO: Add screenshots or terminal GIFs of your favorite scripts below.

<!-- Example:
![Shopping Cart Demo](screenshots/shopping-cart.png)
![API Fetching Demo](screenshots/data-fetching.png)
-->

---

## 🚧 Challenges & Next Steps

### Things that were tricky / worth revisiting

- **Input validation**: Scripts like `chalenges/compound_interest.py` convert input with `float()`/`int()` before checking `isinstance`, which raises a `ValueError` on non-numeric text instead of printing the friendly error message. Wrapping input in `try`/`except ValueError` will fix that.
- **Appending JSON**: `files/write_json_file.py` opens `output/output.json` in append mode (`"a"`), so running it more than once produces invalid JSON (two JSON objects back-to-back). Reading the list first or writing valid JSON would be a great improvement.
- **Multiple inheritance methods**: `oop/multiple_inheritense.py` defines `flee()` and `hunt()` without `self`, so they work on the class (`Fish.hunt()`) rather than instances (`fish.hunt()`).
- **Typos & cleanup**: A few folder/file names have small typos (`chalenges`, `multithreding`, `encription.py`, `inheritense.py`, `list_compehension.py`). `first_steps/modules.py` also calls `help("jwt")`, which requires installing `PyJWT` if you want help output for it.

### What I want to learn next

- Writing automated tests with `pytest`
- Reading and parsing JSON safely with error handling for `requests` (status codes, timeouts)
- Organizing scripts into clean packages with a `requirements.txt` and `LICENSE`
- Exploring `async`/`await` alongside multithreading

---

## 🤝 Contributing

This is a personal learning repo, so feel free to fork it, practice along, or open an issue if you spot a bug or have a tip to share!

## 📄 License

TODO: Choose a license (for example, MIT) and add a `LICENSE` file to this repository.

---

## 🙋 Author

**Md. Nahid Mahmud**

- GitHub: [https://github.com/Nahid-Mahmud/python-practice](https://github.com/Nahid-Mahmud/python-practice)
