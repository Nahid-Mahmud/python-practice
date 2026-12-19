import json
import os

employees = {"name": "nahid", "email": "nahid@gmail.com"}

file_path = "output/output.json"

output_dir = os.path.dirname(file_path)
print(output_dir)
if output_dir:
    os.makedirs(output_dir, exist_ok=True)
try:
    with open(file_path, "a") as file:
        json.dump(employees, file)
        print(f"Text file '{file_path}' Created")
except FileExistsError:
    print("File Already exists")
finally:
    pass
