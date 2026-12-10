# Thali = input("What is your favorite food? \n")

# while Thali != "khichuri":
#     #  Thali zodi q er soman na hoi ! =
#     print("Ar ki khabu")
#     Thali = input("")

# print("Tok ar kichu khaba hobe na! Tui baiar ho")

# number = int(input("Akta number bol, Ami bole dibo jor na bijor! \n"))

# while (number % 2) != 0:
#     print("Aita jor na, Arekta number bol!")
#     number = int(input(""))

# print(f"tor {number} number to jor")


number = int(input("Enter a number between 1-10 \n"))

while number < 0 or number > 10:
    print("Enter a number between 1-10")
    number = int(input(""))

print(f" Your number is {number}")
