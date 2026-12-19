# exception = An event that interrupts the flow of a program
#             (ZeroDivisionError, TypeError, ValueError)
#             1.try, 2.except, 3.finally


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


def parse_number(text):
    try:
        number = int(text)
        print(f"Parsed number: {number}")
    except ValueError:
        print(f"'{text}' is not a valid integer!")
    finally:
        print("Parsing attempt finished.\n")


# 1. Valid division
divide_numbers(10, 2)

# 2. ZeroDivisionError
divide_numbers(10, 0)

# 3. TypeError
divide_numbers(10, "a")

# 4. ValueError
parse_number("42")
parse_number("pizza")
