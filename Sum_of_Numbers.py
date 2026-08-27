n = int(input("Enter the number of terms: "))
total = 0
for i in range(n):
    term = int(input(f"Enter term {i + 1}: "))
    total += term
print(f"The sum of the terms is: {total}")  