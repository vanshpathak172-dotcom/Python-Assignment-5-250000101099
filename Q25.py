# Write a program to demonstrate opening a file in write and read mode (w+).
file = open("write_read_mode.txt", "w+", encoding="utf-8")
file.write("This file uses w+ mode.")
file.seek(0)
print(file.read())
file.close()
