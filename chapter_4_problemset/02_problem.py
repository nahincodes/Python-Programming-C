number=[]
for x in range(6):
    num  = int(input(f"enter {x+1} markes:"))
    number.append(num)

number.sort()
print("The list of marks is:", number)