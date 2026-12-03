# Write a program to count the total number of characters in a text file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python programming\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    contents = file.read()
print("Total characters:", len(contents))
