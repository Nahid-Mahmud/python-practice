# initial_principle_balance = float(input("input the initial amount \n"))
# interest_rate =  float(input("input the interest amount \n"))
# time =  int(input("How many year \n"))

initial_principle_balance = 0
interest_rate = 0
time = 0

while True:
    initial_principle_balance = float(input("input the Principle amount \n"))
    if isinstance(initial_principle_balance, (int, float)) != True:
        print(f"{initial_principle_balance} is not number")
    elif initial_principle_balance < 0:
        print("Principle balance can not be less than zero")
    else:
        break

while True:
    interest_rate = float(input("input the interest amount \n"))
    if isinstance(interest_rate, (int, float)) != True:
        print(f"{interest_rate} is not number")
    elif interest_rate < 0:
        print("interest mount can not be less than zero")
    else:
        break


while True:
    time = int(input("How many year \n"))
    if isinstance(time, (int)) != True:
        print(f"{time} is not number")
    elif time < 0:
        print("Year  can not be less than zero")
    else:
        break


total = initial_principle_balance * pow((1 + interest_rate / 100), time)
print(f"Total ${total}")
