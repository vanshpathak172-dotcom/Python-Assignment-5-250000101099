# Write a program to copy the contents of one text file into another file.
from pathlib import Path

source = Path("source.txt")
if not source.exists():
    source.write_text("This is the content of the source file.\n", encoding="utf-8")

with open(source, "r", encoding="utf-8") as source_file:
    contents = source_file.read()

with open("destination.txt", "w", encoding="utf-8") as destination_file:
    destination_file.write(contents)

print("File copied successfully.")
