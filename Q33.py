# Write a program to count the number of digits and special characters in a text file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python 3.12 @2026!", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    contents = file.read()

digits = sum(1 for character in contents if character.isdigit())
special = sum(1 for character in contents if not character.isalnum() and not character.isspace())
print("Digits:", digits)
print("Special characters:", special)
