# Write a program to read a file and write its contents into another file in reverse character order.
from pathlib import Path

source_name = "source.txt"
if not Path(source_name).exists():
    Path(source_name).write_text("Python Programming", encoding="utf-8")

with open(source_name, "r", encoding="utf-8") as source_file:
    contents = source_file.read()

with open("reverse_characters.txt", "w", encoding="utf-8") as destination_file:
    destination_file.write(contents[::-1])

print("Reversed content saved to reverse_characters.txt")
