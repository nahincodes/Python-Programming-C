# Lab 03 - Problem 1
# swap two variables

a = input("Enter value of a: ")
b = input("Enter value of b: ")

print("Before swap: a =", a, ", b =", b)

temp = a
a = b
b = temp

print("After swap:  a =", a, ", b =", b)

# python also lets us do it in one line like this:
# a, b = b, a
