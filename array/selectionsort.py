a=[4,3,2,1]
for i in range(0,len(a)-1):
    min =i
    for j in range(i+1,len(a)):
        if a[j] < a[min]:
            min = j
    if min != i:
        a[i],a[min]=a[min],a[i]

print(a)


a=[1,2,3,4]
for i in range(len(a)-1,0,-1):
    min =i
    for j in range(i-1,len(a)):
        if a[j] < a[min]:
            min = j
    if min != i:
        a[i],a[min]=a[min],a[i]

print(a)
