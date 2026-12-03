# Write a program to count the number of uppercase and lowercase letters in a file.
from pathlib import Path

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python Programming", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    contents = file.read()

uppercase = sum(1 for character in contents if character.isupper())
lowercase = sum(1 for character in contents if character.islower())
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
