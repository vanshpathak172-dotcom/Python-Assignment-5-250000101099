# Write a program to read a file and display only those lines that start with a particular character.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python is easy.\nJava is popular.\nProgramming is fun.\n", encoding="utf-8")

character = input("Enter starting character: ")
with open(file_name, "r", encoding="utf-8") as file:
    for line in file:
        if line.startswith(character):
            print(line, end="")
