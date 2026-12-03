# Write a program to delete an existing file using the os module.
import os
from pathlib import Path

file_name = "delete_me.txt"
if not os.path.exists(file_name):
    Path(file_name).write_text("This file will be deleted.", encoding="utf-8")

if os.path.isfile(file_name):
    os.remove(file_name)
    print("File deleted successfully.")
else:
    print("File does not exist.")
