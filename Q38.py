# Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
from pathlib import Path

source_name = "source.txt"
if not Path(source_name).exists():
    Path(source_name).write_text("Python File Handling", encoding="utf-8")

with open(source_name, "r", encoding="utf-8") as source_file:
    contents = source_file.read()

with open("uppercase.txt", "w", encoding="utf-8") as destination_file:
    destination_file.write(contents.upper())

print("Uppercase content saved to uppercase.txt")
