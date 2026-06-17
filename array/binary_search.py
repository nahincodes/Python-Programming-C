a=[]
n=int(input("Enter the number of element you want to enter : "))
for i in range(n):
    element= int((input("Enter the element : ")))
    a.append(element)
left=0
right=n-1

terget=int(input("Enter the element you want to search : "))
while(left<=right):
    mid=int((left+right)/2)
    if(a[mid]==terget):
        print(f"Element found at index {mid}")
        break
    elif(a[mid]<terget ):
        left=mid+1
    elif(a[mid]>terget):
        right= mid-1
if(left>right):
 print("Element not found")