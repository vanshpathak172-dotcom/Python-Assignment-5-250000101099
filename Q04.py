# Write a program to read a file line by line using the readline() function.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("First line\nSecond line\nThird line\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
