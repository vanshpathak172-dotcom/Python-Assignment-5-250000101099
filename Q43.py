# Write a program to rename an existing file using the os module.
import os
from pathlib import Path

old_name = "old_name.txt"
new_name = "new_name.txt"

if not os.path.exists(old_name):
    Path(old_name).write_text("This file will be renamed.", encoding="utf-8")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)
print("File renamed successfully.")
