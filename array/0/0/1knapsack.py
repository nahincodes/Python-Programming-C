def knapsack_01(capacity, weights, profits):
    num_items = len(weights)
    dp_table = [[0 for _ in range(capacity + 1)] for _ in range(num_items + 1)]

    for i in range(1, num_items + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] > w:
                dp_table[i][w] = dp_table[i - 1][w]
            else:
                dp_table[i][w] = max(dp_table[i - 1][w], profits[i - 1] + dp_table[i - 1][w - weights[i - 1]])
    return dp_table[num_items][capacity]

print("Welcome to the 0/1 Knapsack Problem Solver!")

    # Get capacity
capacity = int(input("Enter the knapsack capacity: "))

    # Get number of items
num_items = int(input("Enter the number of items: "))

    # Get weights and profits
weights = []
profits = []
print("Now, enter weights and profits for each item:")
for i in range(num_items):
        weights.append(int(input(f"  Enter weight for item {i + 1}: ")))
        profits.append(int(input(f"  Enter profit for item {i + 1}: ")))

    # Calculate and print result
max_profit = knapsack_01(capacity, weights, profits)
print(f"\nThe maximum profit that can be obtained is: {max_profit}")
    
  