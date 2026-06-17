# Example of if-else condition in Python

number = input("Enter a number: ")
number = int(number)
if number > 0:
     print("The number is positive.")
elif number < 0:
    print("The number is less than zero.")
else:
    print("The number is zero.") 

print("end of program")

# # # Python implementation of arrays and array methods

# # # Using the 'array' module for type-constrained arrays (more efficient for numerical data)
# # import array

# # # 1. Array Creation
# # # a. Creating an array of integers
# # int_array = array.array('i', [1, 2, 3, 4, 5])  # 'i' specifies integer type

# # # b. Creating an array of characters
# # char_array = array.array('u', 'hello') # 'u' specifies unicode character type

# # # c. Creating an array of floats
# # float_array = array.array('d', [1.1, 2.2, 3.3]) # 'd' specifies double type (float)

# # # 2. Accessing Array Elements
# # print("Accessing elements:")
# # print(f"int_array[0]: {int_array[0]}")  # Accessing the first element
# # print(f"char_array[2]: {char_array[2]}") # Accessing the third element
# # print(f"float_array[-1]: {float_array[-1]}") # Accessing the last element

# # # 3. Array Slicing
# # print("\nArray slicing:")
# # print(f"int_array[1:4]: {int_array[1:4]}")  # Slicing from index 1 to 3
# # print(f"char_array[:3]: {char_array[:3]}")  # Slicing from the beginning to index 2
# # print(f"float_array[2:]: {float_array[2:]}") # Slicing from index 2 to the end

# # # 4. Array Methods
# # print("\nArray methods:")

# # # a. append(): Adds an element to the end of the array
# # int_array.append(6)
# # print(f"int_array after append(6): {int_array}")

# # # b. extend(): Appends elements from another array
# # new_int_array = array.array('i', [7, 8, 9])
# # int_array.extend(new_int_array)
# # print(f"int_array after extend([7, 8, 9]): {int_array}")

# # # c. insert(): Inserts an element at a specific index
# # int_array.insert(0, 0)  # Insert 0 at index 0
# # print(f"int_array after insert(0, 0): {int_array}")

# # # d. pop(): Removes and returns the element at a specific index (or the last element)
# # popped_element = int_array.pop(2)
# # print(f"int_array after pop(2): {int_array}, popped element: {popped_element}")

# # # e. remove(): Removes the first occurrence of a specific element
# # int_array.remove(8)
# # print(f"int_array after remove(8): {int_array}")

# # # f. index(): Returns the index of the first occurrence of a specific element
# # index_of_4 = int_array.index(4)
# # print(f"Index of 4: {index_of_4}")

# # # g. reverse(): Reverses the order of elements in the array
# # int_array.reverse()
# # print(f"int_array after reverse(): {int_array}")

# # # h. count(): Returns the number of occurrences of a specific element
# # count_of_1 = int_array.count(1)
# # print(f"Count of 1: {count_of_1}")

# # # i. tolist(): Converts the array to a list
# # int_list = int_array.tolist()
# # print(f"int_array as list: {int_list}")

# # # 5. Iterating through an array
# # print("\nIterating through an array:")
# # for element in int_array:
# #     print(element)

# # # 6. Checking if an element exists
# # print("\nChecking if an element exists:")
# # if 3 in int_array:
# #     print("3 exists in the array")
# # else:
# #     print("3 does not exist in the array")

# # if 10 in int_array:
# #     print("10 exists in the array")
# # else:
# #     print("10 does not exist in the array")

# # # 7. Getting the length of an array
# # print(f"\nLength of int_array: {len(int_array)}")

# # # 8. Array Concatenation
# # array_1 = array.array('i', [1, 2, 3])
# # array_2 = array.array('i', [4, 5, 6])
# # concatenated_array = array_1 + array_2
# # print(f"Concatenated array: {concatenated_array}")

# # # 9. Array repetition
# # repeated_array = array_1 * 3
# # print(f"Repeated array: {repeated_array}")

# # Important Note:
# # The 'array' module is best suited for numerical data due to its type-specific nature.
# # For general-purpose arrays with mixed data types, lists are often more convenient.
# # Lists are more flexible, but arrays are more memory-efficient for numerical computations.
# # 10. Creating a simple array using list
# simple_array = [10, 20, 30, 40, 50]
# print(f"Simple array: {simple_array}")

# # Accessing elements in the simple array
# print(f"First element: {simple_array[0]}")
# print(f"Last element: {simple_array[-1]}")

# # Slicing the simple array
# print(f"Sliced array (index 1 to 3): {simple_array[1:4]}")

# # Adding an element to the simple array
# simple_array.append(60)
# print(f"Simple array after append(60): {simple_array}")

# # Removing an element from the simple array
# simple_array.remove(20)
# print(f"Simple array after remove(20): {simple_array}")

# # Iterating through the simple array
# print("Iterating through the simple array:")
# for element in simple_array:
#     print(element)