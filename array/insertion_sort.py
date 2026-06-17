a=[]
n=int(input("Enter the number of element you want to enter : "))
for i in range(n):
    element= int((input("Enter the element : ")))
    a.append(element)
    a.sort()
for j in range(1,len(a)):
    key=a[j]
    i = j-1
    while (i>=0 and a[i]>key):
        a[i+1]=a[i]
        i=i-1
    a[i+1]=key

print(a)


# def insertion_sort_string_by_length(arr):

#     for i in range(1, len(arr)):
#         key_string = arr[i]
#         key_length = len(key_string)
#         j = i - 1
#         # Compare based on length. Standard insertion sort is stable.
#         while j >= 0 and key_length < len(arr[j]):
#             arr[j + 1] = arr[j]
#             j -= 1
#         arr[j + 1] = key_string
#     # No explicit return needed as the list is sorted in-place.
# insertion_sort_string_by_length("fsdjhdjhdfdcnhbjdfj")
# print(a)