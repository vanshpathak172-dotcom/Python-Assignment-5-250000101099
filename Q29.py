# Write a program to read a file from a specified file pointer position.
from pathlib import Path

file_name = "position_read.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python Programming Language", encoding="utf-8")

position = int(input("Enter file pointer position: "))
with open(file_name, "r", encoding="utf-8") as file:
    file.seek(position)
    print("Remaining content:", file.read())
