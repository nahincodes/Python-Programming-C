
def input_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            element = int(input(f"Enter element at position ({i},{j}): "))
            row.append(element)
        matrix.append(row)
    return matrix
rows = int(input("Enter the number of rows: "))
cols = int(input("Enter the number of columns: "))
matrix = input_matrix(rows, cols)
print("The entered 4x4 matrix is:")
for row in matrix:
    print(row)
a=[]
for i in range(0, rows):
     a.append(matrix[i][i])

print("diagonal element: ",a)
n=len(a)
for i in range(0, n-1):
    min = i
    for j in range(i+1, len(a)):
        if a[j] < a[min]:
            min = j
    if min != i:
        a[i], a[min] = a[min], a[i]
print("sorted diagonal element: ",a)