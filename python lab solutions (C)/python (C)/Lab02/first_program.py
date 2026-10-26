# Lab 02 - Problem 3
# exploring IDLE / Colab with some previous programming knowledge

x = 5
y = "John"
print(x)
print(y)


username = input("Enter username: ")

print("Username is:", username)
print("Username is: " + username)
print(type(username))   # input() always gives a string

# trying some basic calculations
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", a + b)
print("Difference =", a - b)
print("Product =", a * b)
if b != 0:
    print("Division =", a / b)
else:
    print("Can't divide by zero")
