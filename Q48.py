# Write a program to demonstrate the use of os.path.exists() and os.path.getsize().
import os
from pathlib import Path

file_name = "size_demo.txt"
if not os.path.exists(file_name):
    Path(file_name).write_text("Checking file size.", encoding="utf-8")

if os.path.exists(file_name):
    print("File exists.")
    print("File size:", os.path.getsize(file_name), "bytes")
else:
    print("File does not exist.")
