# Write a program to demonstrate opening a file in write mode (w).
file = open("write_mode.txt", "w", encoding="utf-8")
file.write("This file is opened in write mode.")
file.close()

print("Data written to write_mode.txt")
