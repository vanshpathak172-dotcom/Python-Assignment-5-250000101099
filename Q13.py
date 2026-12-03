# Write a program to write multiple lines into a file using the writelines() function.
lines = ["First line\n", "Second line\n", "Third line\n"]

with open("multiple_lines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

print("Lines written successfully.")
