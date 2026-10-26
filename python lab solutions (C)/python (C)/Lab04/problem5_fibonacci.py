# Lab 04 - Problem 5
# print fibonacci numbers below N

N = int(input("Enter N: "))

a = 0
b = 1

if N <= 0:
    print("No fibonacci numbers below", N)
else:
    print("Fibonacci numbers below", N, ":")
    while a < N:
        print(a, end=" ")
        a, b = b, a + b
    print()
