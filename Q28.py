# Write a program to change the file pointer position using seek().
with open("seek_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Python Programming")
    file.seek(7)
    print("Content from position 7:", file.read())
