# def myfunc(*args):
#     print(args)
#     print(type(args))

# myfunc(1, 2, 3, 4, 5)
# myfunc('a', 'b', 'c')

# def my_function(child3, child2, child1):
#   print("The youngest child is " + child3)
 

# my_function(child1 = "Emil", child2 = "Tobias", child3 = "Linus")
# # print(type(my_function))

# def add_numbers(*args):
#     print(args)
#     print(sum(args))
#     print("Checking does tuple got changed: ",  args)

# add_numbers(10, 20, 30)
# def test(*items):
#     print(items[1])
# test("A", "B")

# def my_function():
#     print("Hello!")
#     return 1
# print(type(my_function))
# print(type(my_function()))

def show_items(items):
    print(items)
    print(type(items))
    for i in items:
        print(i)


show_items(["Emil", "Tobias", "Linus"])