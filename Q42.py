# Write a program to display the name and other available information of a file using appropriate file-related functions.
import os
from pathlib import Path

file_name = "file_info.txt"
Path(file_name).write_text("Sample file information.", encoding="utf-8")

print("File name:", os.path.basename(file_name))
print("Absolute path:", os.path.abspath(file_name))
print("File size:", os.path.getsize(file_name), "bytes")
print("Is file:", os.path.isfile(file_name))
