a=[4,2,2,8,3,3,1,7,0,6,4,5,1,2,8,9,3]
n=len(a)
k=max(a)
count=[0]*(k+1)
b=[0]*n
for i in range (n):
    count[a[i]]=count[a[i]]+1
for i in range(1,k+1):
    count[i]=count[i]+count[i-1]
for i in range(n-1,-1,-1):
    count[a[i]]=count[a[i]]-1
    b[count[a[i]]]=a[i]
for i in range(n):
    a[i]=b[i]

print(a)