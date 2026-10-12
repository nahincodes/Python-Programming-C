myname = "Muhtasim Fuad Nahin"
# from last counting of a string starts from -1

myname_short = myname[-5:-1]
print(myname_short)
print(myname[:8]) #is same as print(name[0:8])
print(myname[1:]) #is same as print(name[1: length])

name = "Hisenberg"
#name[0] = "M"   # ❌ Error: 'str' object does not support item assignment
print (name[1:len(name):2])
a = 'Hello'
b = "Hello"

print(a == b)

number = '0123456789'
print (number[0:9:3])
print (number[1:9:3])
