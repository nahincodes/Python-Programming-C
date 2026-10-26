# fruits = ["apple", "banana", "orange", "grape", "kiwi"]
# for i in fruits:
#     print(i, end=", ")
# print()

# fruits = ["apple", "banana", "orange", "grape", "kiwi"]
# for i in fruits:
#     print(i, fruits.index(i), end=", ")
# print()

# fruits= ["apple", "banana", "orange", "grape", "kiwi" ]

# for i, value in enumerate(fruits):
#     print(i,value, end=", ")

# print()
# fruits = ["apple", "banana", "orange", "grape", "kiwi"]
# for i, value in enumerate(fruits):
#      print(i, value)


# fruits = ["apple", "banana", "orange", "grape", "kiwi"]
# for i in fruits:
#     print(i)
#     if(i == "banana"):
#         break
# print()
# print()
# print()
# print()
# print(" working with continue statement")

# fruits = ["apple", "banana", "orange", "grape", "kiwi"]
# for i in fruits:
    
#     if(i == "banana"):
#         continue
#     print(i)


fruits = ["apple", "banana", "orange", "grape", "kiwi"]

for f in fruits:
    if f == "orange":
        print("Found orange, stopping!")
        break
    elif f == "banana":
        print("Skip banana!")
        continue
    print("Fruit:", f)
