# Write a program to append additional text to an existing file.
file_name = "append_text.txt"

with open(file_name, "a", encoding="utf-8") as file:
    file.write("This text is appended to the file.\n")

print("Text appended successfully.")
