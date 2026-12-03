# Write a program to display only those lines of a file that contain a particular word.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python is easy.\nJava is popular.\nPython is powerful.\n", encoding="utf-8")

word = input("Enter the word to search: ")
with open(file_name, "r", encoding="utf-8") as file:
    for line in file:
        if word.lower() in line.lower():
            print(line, end="")
