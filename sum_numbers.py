
# Sum of Numbers from 1 to N

n = int(input("Enter the value of N: "))

total = 0
even_sum = 0
odd_sum = 0

if n <= 0:
    print("Please enter a positive number")

else:
    for i in range(1, n + 1):

        total = total + i

        if i % 2 == 0:
            even_sum = even_sum + i
        else:
            odd_sum = odd_sum + i

    print("\n----- SUM CALCULATION -----")
    print("Sum of numbers:", total)
    print("Sum of even numbers:", even_sum)
    print("Sum of odd numbers:", odd_sum)

    print("\nNumbers from 1 to", n, ":")

    i = 1
    while i <= n:
        print(i, end=" ")
        i = i + 1

    print("\nSquare of numbers:")

    for i in range(1, n + 1):
        print(i, "x", i, "=", i * i)
