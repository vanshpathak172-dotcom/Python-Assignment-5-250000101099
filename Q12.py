# Write a program to write five student names into a text file.
names = ["Aman", "Riya", "Rahul", "Priya", "Neha"]

with open("students.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")

print("Five student names written to students.txt")
