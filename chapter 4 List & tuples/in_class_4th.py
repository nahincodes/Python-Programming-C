fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist =[]
for x in fruits:
    newlist.append(x)
    if 'a' in x:
        print("Yes, 'a' is present in", x)

print(newlist)