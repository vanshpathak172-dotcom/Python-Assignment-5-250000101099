# Write a program to search for a specific word in a file and display whether it exists.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python is a programming language.", encoding="utf-8")

word = input("Enter the word to search: ")
with open(file_name, "r", encoding="utf-8") as file:
    words = file.read().lower().split()

found = any(item.strip(".,!?;:\"'()[]{}") == word.lower() for item in words)
print("Word exists in the file." if found else "Word does not exist in the file.")
