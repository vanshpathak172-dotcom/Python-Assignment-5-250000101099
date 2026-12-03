# Write a program to display the contents of a file in reverse order of lines.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("First line\nSecond line\nThird line\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    lines = file.readlines()

for line in reversed(lines):
    print(line, end="")
