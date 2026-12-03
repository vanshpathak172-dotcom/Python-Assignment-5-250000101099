# Write a program to read only the first 10 characters from a file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python programming", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    print(file.read(10))
