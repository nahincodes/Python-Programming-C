def read_int(prompt):
    print(prompt, end='')
    num = 0
    sign = 1
    ch = input()
    i = 0
    if len(ch) > 0 and ch[0] == '-':
        sign = -1
        i = 1
    while i < len(ch):
        if ch[i] >= '0' and ch[i] <= '9':
            num = num * 10 + (ord(ch[i]) - ord('0'))
        i += 1
    return sign * num

# Function to print optimal parenthesization
def print_parenthesis(s, i, j):
    if i == j:
        print(f"A{i}", end='')
    else:
        print("(", end='')
        print_parenthesis(s, i, s[i][j])
        print_parenthesis(s, s[i][j] + 1, j)
        print(")", end='')
# Function to read an array of integers from user
def read_int_array(n, prompt):
    arr = []
    for i in range(n):
        val = read_int(prompt + " element " + str(i) + ": ")
        arr.append(val)
    return arr
def matrix_chain_multiplication():
    n = read_int("Enter number of matrices: ")
    print("Enter the dimensions array (length should be n+1):")
    p = read_int_array(n+1, "Dimension")
    dp = []
    s = []
    for i in range(n+1):
        row = []
        split_row = []
        for j in range(n+1):
            if i == j:
                row.append(0)
                split_row.append(0)
            else:
                row.append(1000000000)  
                split_row.append(0)
        dp.append(row)
        s.append(split_row)
        # Print initial dp table
        print("Initial DP table:")
        for row in dp:
            print(row)
        print()
    # l is chain length
    l = 2
    while l <= n:
        i = 1
        while i <= n - l + 1:
            j = i + l - 1
            k = i
            while k < j:
                # Calculate cost
                cost = dp[i][k] + dp[k+1][j] + p[i-1]*p[k]*p[j]
                # If cost is less than current, update
                if cost < dp[i][j]:
                    dp[i][j] = cost
                    s[i][j] = k
                k += 1
            i += 1
        l += 1
    
    print("Minimum number of multiplications required:", dp[1][n])
    print("Optimal parenthesization: ", end='')
    print_parenthesis(s, 1, n)
    print()

# Run the function
matrix_chain_multiplication()