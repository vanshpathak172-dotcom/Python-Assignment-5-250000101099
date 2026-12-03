# Write a program to demonstrate the difference between write mode and append mode.
with open("mode_demo.txt", "w", encoding="utf-8") as file:
    file.write("This text is written in write mode.\n")

with open("mode_demo.txt", "a", encoding="utf-8") as file:
    file.write("This text is added in append mode.\n")

with open("mode_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
