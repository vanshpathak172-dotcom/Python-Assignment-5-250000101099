# Write a program to demonstrate opening a file in read mode (r).
from pathlib import Path

file_name = "read_mode.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("This file is opened in read mode.", encoding="utf-8")

file = open(file_name, "r", encoding="utf-8")
print(file.read())
file.close()
