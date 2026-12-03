# Write a program to read all lines of a file using the readlines() function.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("First line\nSecond line\nThird line\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    lines = file.readlines()
    print(lines)
