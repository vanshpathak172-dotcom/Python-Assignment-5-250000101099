# Write a program to find the longest word in a text file.
from pathlib import Path
import string

file_name = "sample.txt"
if not Path(file_name).exists():
    Path(file_name).write_text("Python programming is interesting and useful.", encoding="utf-8")

with open(file_name, "r", encoding="utf-8") as file:
    words = [word.strip(string.punctuation) for word in file.read().split()]

words = [word for word in words if word]
if words:
    print("Longest word:", max(words, key=len))
else:
    print("The file contains no words.")
