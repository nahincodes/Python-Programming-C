import sys

def matrix_chain_order(p):
    n = len(p) - 1  # Number of matrices
    m = [[0 for _ in range(n)] for _ in range(n)]
    s = [[0 for _ in range(n)] for _ in range(n)]

    # l is chain length
    for l in range(2, n + 1):
        for i in range(n - l + 1):
            j = i + l - 1
            m[i][j] = sys.maxsize
            for k in range(i, j):
                cost = m[i][k] + m[k+1][j] + p[i]*p[k+1]*p[j+1]
                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k
    return m, s

def print_optimal_parens(s, i, j):
    if i == j:
        return f"A{i+1}"
    else:
        left = print_optimal_parens(s, i, s[i][j])
        right = print_optimal_parens(s, s[i][j] + 1, j)
        return f"({left} x {right})"

def main():
    print("Matrix Chain Multiplication - Cost and Parenthesis Finder")
    
    n = int(input("Enter the number of matrices: "))
    print(f"Enter {n + 1} dimensions (e.g., for A1: 10x20 and A2: 20x30, input: 10 20 30):")
    
    p = list(map(int, input("Enter dimensions: ").strip().split()))
    
    if len(p) != n + 1:
        print(f"Error: You must enter exactly {n + 1} numbers.")
        return

    m, s = matrix_chain_order(p)
    min_cost = m[0][n - 1]
    optimal_order = print_optimal_parens(s, 0, n - 1)

    print("\nMinimum number of scalar multiplications needed:", min_cost)
    print("Optimal parenthesization:", optimal_order)

if __name__ == "__main__":
    main()
