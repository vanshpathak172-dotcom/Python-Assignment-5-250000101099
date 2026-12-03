# Write a program to read the entire contents of a file using the read() function.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python file handling example.\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    contents = file.read()
    print(contents)
