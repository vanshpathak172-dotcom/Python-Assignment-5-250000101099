# Write a program to display the current file pointer position using tell().
with open("pointer_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Python file handling")
    print("Position after writing:", file.tell())
    file.seek(0)
    print("Position after seek(0):", file.tell())
    file.read(6)
    print("Position after reading 6 characters:", file.tell())
