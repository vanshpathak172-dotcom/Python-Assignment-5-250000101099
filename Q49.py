# Write a program to rename a text file and then display its contents.
import os
from pathlib import Path

old_name = "before_rename.txt"
new_name = "after_rename.txt"

if not os.path.exists(old_name):
    Path(old_name).write_text("This is the renamed file content.", encoding="utf-8")

if os.path.exists(new_name):
    os.remove(new_name)

os.rename(old_name, new_name)

with open(new_name, "r", encoding="utf-8") as file:
    print(file.read())
