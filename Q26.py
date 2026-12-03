# Write a program to demonstrate opening a file in append and read mode (a+).
file = open("append_read_mode.txt", "a+", encoding="utf-8")
file.write("A new line added using a+ mode.\n")
file.seek(0)
print(file.read())
file.close()
