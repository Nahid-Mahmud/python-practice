# name = input("What is Your Name: \n")


# while name == "":
#     print("Please enter your name ")
#     name = input("What is Your Name: \n")

# print(f"Your name is : {name}")


age = int(input("What is Your age: \n"))

while age <= 0:
    print("Age can not be negative")
    age = int(input("Enter Your age again: \n"))

print(f"You age is {age}")
