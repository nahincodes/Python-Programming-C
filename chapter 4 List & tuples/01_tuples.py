thistuple=( "Kiwi", "mango","apple", "banana", "cherry")
print(thistuple)
print("Length of the tuple:", len(thistuple))

thislist = [100, 50, 65, 82, 23]
print("Printing the length of the list ", len(thislist))





a =(1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10)
print(type(a))
b = (1)
print("this will print the type of b and it is int:", type(b))
c = (1,)
print("this will print the type of c and it is tuple:", type(c))
a.count(1)
print("this will print the count of 1 in a:", a.count(1))
print("this will print the index of 3 in a:", a.index(3))
newtuple = a + c
print("this will print the new tuple after adding a and c:", newtuple)


