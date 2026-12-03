# Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
import os

file_name = "temporary_file.txt"

file = open(file_name, "w", encoding="utf-8")
file.write("This file is created for demonstrating file handling.")
file.close()

file = open(file_name, "r", encoding="utf-8")
print("File contents:", file.read())
file.close()

if os.path.exists(file_name):
    os.remove(file_name)
    print("File closed and deleted successfully.")
