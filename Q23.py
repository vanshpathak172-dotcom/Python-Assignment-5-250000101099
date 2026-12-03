# Write a program to demonstrate opening a file in append mode (a).
file = open("append_mode.txt", "a", encoding="utf-8")
file.write("This line is added using append mode.\n")
file.close()

print("Data appended to append_mode.txt")
