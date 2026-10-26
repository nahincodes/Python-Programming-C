# Lab 04 - Problem 2
# countdown to zero using while loop

n = int(input("Enter a number: "))

if n < 0:
    print("Please enter a non-negative number")
else:
    while n >= 0:
        print(n)
        n -= 1
    print("Done!")
