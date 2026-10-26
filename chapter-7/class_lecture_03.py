size = ["big", "medium", "small"]
fruits = ["apple", "banana", "cherry"]
for i in size:
    for j in fruits:
        print(i,j)


print()
print()
print()
print()

fruits = ["apple", "banana", "orange"]

for f in fruits:
    if f == "banana":
        pass   # do nothing for banana

    else:
        print("Fruit:", f)
