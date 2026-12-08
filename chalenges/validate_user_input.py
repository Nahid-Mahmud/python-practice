

username = input("Enter a username: \n")

username_length = len(username)

contains_spaces = username.find(" ")

onlyAlphabetical = username.isalpha()
print(onlyAlphabetical)

if (username_length >= 12) :
    print("username can no longer than 12 characters")
    exit()
elif (contains_spaces != -1) :
    print("username can not have spaces")
    exit()
elif (onlyAlphabetical != True) :
    print("username can not have digits")
    exit()
else:
    pass

print(f"You have set the username {username}")





