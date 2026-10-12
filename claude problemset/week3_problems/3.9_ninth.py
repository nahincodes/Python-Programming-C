word = input("Enter a word: ")
reverse =word[::-1]
if word == reverse:
    print("The word is a palindrome.")
else:
    print("The word is not a palindrome.")