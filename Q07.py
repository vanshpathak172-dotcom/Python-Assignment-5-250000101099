# Write a program to count the total number of lines in a text file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("First line\nSecond line\nThird line\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    print("Total lines:", sum(1 for line in file))
