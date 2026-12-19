import os

text_data = "I Love Python!"

file_path = "output/output.txt"

output_dir = os.path.dirname(file_path)
print(output_dir)
if output_dir:
    os.makedirs(output_dir, exist_ok=True)
try:
    with open(file_path, "w") as file:
        file.write(text_data)
        print(f"Text file '{file_path}' Created")
except FileExistsError:
    print("File Already exists")
finally:
    pass
