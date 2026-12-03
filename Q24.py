# Write a program to demonstrate opening a file in read and write mode (r+).
from pathlib import Path

file_name = "read_write_mode.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Original file content.", encoding="utf-8")

file = open(file_name, "r+", encoding="utf-8")
print("Existing content:", file.read())
file.seek(0)
file.write("Updated")
file.close()

print("File updated using r+ mode.")
