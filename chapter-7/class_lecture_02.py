# we will learn range function in python
# range(start, stop, step)

# start → where counting begins (default = 0)

# stop → where counting ends (exclusive, not included)

# step → how much to increase each time (default = 1)

# for i in range(5):
#     print(i, end =", ")
# print()
# print()
# print()
# print()
# print()
# for i in range (2,10):
  
#     if (i == 9):

#         print(i)
#         break
#     print(i, end=",")

for i in range(0, 10, 2):
    
    if (i == 8):
        # print(i)
        continue
    print(i)
else:
    print("Loop completed without break")




