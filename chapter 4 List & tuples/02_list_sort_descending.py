thislist = [100, 50, 65, 82, 23]
thislist.sort()
print("Printing sorted list ", thislist)
thislist.reverse()
print("Printing reversed list ",thislist)
# .sort(reverse=True) → organizes the list into descending order.
thislist.sort(reverse=True)
print("Printing list in descending order ", thislist)

#copy of a list
newlist= thislist.copy()
print("Printing copy of the list ", newlist)