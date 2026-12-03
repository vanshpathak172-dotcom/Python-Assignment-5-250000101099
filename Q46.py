# Write a program to display all filenames present in a specified directory.
import os

directory_name = input("Enter directory path: ")
if os.path.isdir(directory_name):
    for file_name in os.listdir(directory_name):
        print(file_name)
else:
    print("Directory does not exist.")
