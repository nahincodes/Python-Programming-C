list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
print ("Joining two lists ", list1 + list2)# it does not change the original lists, it creates a new list
print(list1)
print(list2)

for x in list2:
    list1.append(x)
print("Printing list1 after joining ", list1)
