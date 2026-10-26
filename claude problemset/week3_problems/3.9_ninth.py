word = input("Enter a word: ")
reverse =word[::-1]
if word == reverse:
    print("TRUE,The word is a palindrome.")
else:
    print("FALSE,The word is not a palindrome.")

    # Check if a word is a palindrome ("level", "madam") ignoring case, and print True/False.