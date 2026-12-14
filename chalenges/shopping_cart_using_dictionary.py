menu = {
    "popcorn": 6.00,
    "nachos": 4.50,
    "pizza": 3.00,
    "pretzel": 3.50,
    "fries": 2.50,
    "chips": 1.00,
    "soda": 3.00,
    "lemonade": 4.25,
}

cart = []
total = 0

print("---------- Menu ----------")
for keys, values in menu.items():
    print(f"{keys:10} : {values:.2f}")

while True:
    food = input("Enter your desire food: ( q to exit) \n")

    if food.lower() == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food_item in cart:
    total = total + menu.get(food_item)


print(f"Total : ${total:.2f}")
