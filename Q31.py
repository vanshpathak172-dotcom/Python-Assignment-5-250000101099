# Write a program to count the number of vowels in a text file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python programming", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    contents = file.read().lower()

count = sum(1 for character in contents if character in "aeiou")
print("Number of vowels:", count)
