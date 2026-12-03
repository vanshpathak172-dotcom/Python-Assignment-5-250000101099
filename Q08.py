# Write a program to count the total number of words in a text file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python is an easy programming language.", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    words = file.read().split()
print("Total words:", len(words))
