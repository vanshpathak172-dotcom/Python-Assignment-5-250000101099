# Write a program to store the first 100 natural numbers in a text file.
with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    for number in range(1, 101):
        file.write(f"{number}\n")

print("First 100 natural numbers saved.")
