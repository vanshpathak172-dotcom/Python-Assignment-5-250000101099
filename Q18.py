# Write a program to write student details such as name, roll number and marks into a file.
name = input("Enter student name: ")
roll_number = input("Enter roll number: ")
marks = input("Enter marks: ")

with open("student_details.txt", "w", encoding="utf-8") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Roll number: {roll_number}\n")
    file.write(f"Marks: {marks}\n")

print("Student details saved.")
