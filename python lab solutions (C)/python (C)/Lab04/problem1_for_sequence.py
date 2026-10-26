# Lab 04 - Problem 1
# for loop over different sequences

fruits = ["apple", "banana", "cherry", "mango"]

print("Looping over a list:")
for fruit in fruits:
    print(fruit)

print("\nLooping over a string:")
for letter in "Python":
    print(letter)

print("\nLooping with index (enumerate):")
for i, fruit in enumerate(fruits):
    print(i, fruit)

print("\nLooping over a range:")
for n in range(1, 11):
    print(n, end=" ")
print()
