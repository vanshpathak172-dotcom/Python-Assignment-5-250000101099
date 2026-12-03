# Write a Python program to open an existing text file in read mode and display its contents.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Welcome to Python programming.\nThis is a sample text file.\n", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    print(file.read())
