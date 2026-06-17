def knapsack_01(capacity, weights, profits):
    """
    Solves the 0/1 knapsack problem using dynamic programming.

    Args:
        capacity: The maximum weight capacity of the knapsack.
        weights: A list of the weights of the items.
        profits: A list of the profits (values) of the items.

    Returns:
        The maximum profit that can be obtained.
    """
    num_items = len(weights)

    # Initialize a 2D array (similar to m[i][w] in your logic)
    # Rows represent items (0 to num_items), columns represent capacity (0 to capacity)
    dp_table = [[0 for _ in range(capacity + 1)] for _ in range(num_items + 1)]

    # Iterate through the items
    for i in range(1, num_items + 1):
        # Iterate through the capacities
        for w in range(1, capacity + 1):
            # Case 1: If the current item's weight is greater than the current capacity,
            # we cannot include it. The maximum profit remains the same as with the
            # previous item.
            if weights[i - 1] > w:
                dp_table[i][w] = dp_table[i - 1][w]
            # Case 2: If the current item's weight is less than or equal to the current
            # capacity, we have two choices:
            #   1. Exclude the current item: The maximum profit is the same as with
            #      the previous item (dp_table[i - 1][w]).
            #   2. Include the current item: The maximum profit is the profit of the
            #      current item plus the maximum profit we could get with the remaining
            #      capacity (dp_table[i - 1][w - weights[i - 1]]).
            else:
                dp_table[i][w] = max(dp_table[i - 1][w],
                                   profits[i - 1] + dp_table[i - 1][w - weights[i - 1]])
    # The maximum profit will be at the bottom-right cell of the dp_table
    return dp_table[num_items][capacity]

# Example usage:
profits = [2, 3, 1, 4]
weights = [3, 4, 6, 5]
capacity = 8
max_profit = knapsack_01(capacity, weights, profits)
print(f"Maximum profit: {max_profit}")