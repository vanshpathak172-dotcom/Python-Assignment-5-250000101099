# Write a program to merge the contents of two text files into a third file.
from pathlib import Path

for file_name, sample in [
    ("first.txt", "Content of first file.\n"),
    ("second.txt", "Content of second file.\n")
]:
    if not Path(file_name).exists():
        Path(file_name).write_text(sample, encoding="utf-8")

with open("first.txt", "r", encoding="utf-8") as first_file:
    first_contents = first_file.read()

with open("second.txt", "r", encoding="utf-8") as second_file:
    second_contents = second_file.read()

with open("merged.txt", "w", encoding="utf-8") as output_file:
    output_file.write(first_contents)
    output_file.write(second_contents)

print("Files merged into merged.txt")
