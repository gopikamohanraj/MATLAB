
# Multiplication Table Generator

num = int(input("Enter a number: "))
limit = int(input("Enter table limit: "))

print("\nMultiplication Table of", num)

for i in range(1, limit + 1):
    result = num * i
    print(num, "x", i, "=", result)

print("\nEven Multiples:")

for i in range(1, limit + 1):
    if (num * i) % 2 == 0:
        print(num * i, end=" ")

print("\n\nOdd Multiples:")

for i in range(1, limit + 1):
    if (num * i) % 2 != 0:
        print(num * i, end=" ")
