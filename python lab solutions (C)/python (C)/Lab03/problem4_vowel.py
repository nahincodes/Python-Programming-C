# Lab 03 - Problem 4
# check if a character is vowel or not

ch = input("Enter a character: ").lower()

if len(ch) != 1:
    print("Please enter only one character")

elif ch in "aeiou" and len(ch) == 1:
    print("It is a vowel")
else:
    print("It is not a vowel")

