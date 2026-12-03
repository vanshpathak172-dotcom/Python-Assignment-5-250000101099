# Write a program to create a new directory using the os module.
import os

directory_name = "new_directory"
os.makedirs(directory_name, exist_ok=True)
print("Directory created:", directory_name)
