import os

file_path = os.path.join(os.path.dirname(__file__), "test")
if os.path.exists(file_path):
    print("Path exists")
    if os.path.isfile(file_path):
        print("You found a file")
    elif os.path.isdir(file_path):
        print("You found a folder")
else:
    print("Path doesn't exist!")
