# Default arguments: fallback values used when an argument is omitted.
# Parameters with defaults must come after parameters without defaults.


def net_price(list_price: float, discount: float = 0, tax: float = 0.05) -> float:
    return list_price * (1 - discount) * (1 + tax)


print(f"{net_price(500):.2f}")  # Uses discount=0, tax=0.05 -> 525.0
print(net_price(500, 0.1))  # Overrides discount=0.1 -> 472.5
print(net_price(500, 0.1, 0))  # Overrides both -> 450.0


# def greet(name, greeting="Hello"):
#     return f"{greeting}, {name}!"


# print(greet("Nahid"))
# print(greet("Nahid", "Welcome"))
