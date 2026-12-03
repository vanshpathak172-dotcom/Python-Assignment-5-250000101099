# Write a program to check whether a specified file exists using standard file-related functions.
import os

file_name = input("Enter file name: ")
if os.path.isfile(file_name):
    print("The file exists.")
else:
    print("The file does not exist.")
