# Write a program to count the occurrences of a particular word in a text file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python is easy. Python is useful.", encoding="utf-8")

word = input("Enter the word to count: ")
with open(file_name, "r", encoding="utf-8") as file:
    words = file.read().lower().split()

count = sum(1 for item in words if item.strip(".,!?;:\"'()[]{}") == word.lower())
print("Occurrences:", count)
