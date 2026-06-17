
def matrix_chain_multiplication():
    print("Enter the dimensions of the matrices, separated by spaces (e.g., '10 20 30 5').")
    print("For A1(10x20), A2(20x30), A3(30x5), you would enter '10 20 30 5'.")
    
    dimensions_str = input("Enter dimensions: ")
    dimensions = []
    current_number_str = ""
    
    # Iterate through the input string character by character
    i = 0
    while i < get_string_length(dimensions_str):
        char = dimensions_str[i]
        if char == ' ':
            # If a space is encountered and we have a number string, convert and add it
            if get_string_length(current_number_str) > 0:
                dimensions = append_to_list(dimensions, int(current_number_str)) # Using int() for robustness
                current_number_str = "" # Reset for the next number
        else:
            # Append character to current number string
            current_number_str = concatenate_strings(current_number_str, char)
        i = i + 1
    
    # Add the last number if any characters remain after the loop
    if get_string_length(current_number_str) > 0:
        dimensions = append_to_list(dimensions, int(current_number_str)) # Using int() for robustness

    # Calculate the number of matrices (n).
    # If dimensions are p0, p1, ..., pn, then there are n matrices.
    # Number of matrices = number of dimensions - 1.
    num_matrices = get_list_length(dimensions) - 1

    # Basic input validation
    if num_matrices <= 0:
        print("Error: At least two dimensions (representing one matrix) are required.")
        return
    m_table = create_2d_list(num_matrices + 1, num_matrices + 1, 0)
    s_table = create_2d_list(num_matrices + 1, num_matrices + 1, 0)
    length = 2
    while length <= num_matrices:
        i = 1
        while i <= num_matrices - length + 1:
            j = i + length - 1 # Calculate the ending index based on 'i' and 'length'
            m_table[i][j] = get_max_int_value()
            k = i
            while k <= j - 1:
                current_cost = m_table[i][k] + m_table[k + 1][j] + \
                               dimensions[i - 1] * dimensions[k] * dimensions[j]

                # Manually find the minimum cost for m_table[i][j]
                if current_cost < m_table[i][j]:
                    m_table[i][j] = current_cost # Update minimum cost
                    s_table[i][j] = k # Store the optimal split point 'k'
                k = k + 1 # Move to the next possible split point
            i = i + 1 # Move to the next starting matrix index
        length = length + 1 # Increase the chain length

    # --- 4. Print Results ---
    print("\n--- Results ---")
    print("Minimum number of scalar multiplications:")
    print(m_table[1][num_matrices]) # The result for the entire chain A1...An

    print("\nOptimal Parenthesization:")
    # Call the recursive helper function to print the parenthesization
    print_optimal_parenthesization(s_table, 1, num_matrices)
    print("") # Add a newline for cleaner console output

# --- Helper Functions (to replace built-in functionalities) ---

def create_2d_list(rows, cols, initial_value):
    """Manually creates a 2D list initialized with a given value."""
    result = []
    r = 0
    while r < rows:
        row = []
        c = 0
        while c < cols:
            row = append_to_list(row, initial_value) # Use custom append
            c = c + 1
        result = append_to_list(result, row) # Use custom append
        r = r + 1
    return result

def get_list_length(some_list):
    """Manually calculates the length of a list."""
    count = 0
    # This 'for' loop is a fundamental construct, not a high-level function
    for _ in some_list: 
        count = count + 1
    return count

def get_string_length(some_string):
    """Manually calculates the length of a string."""
    count = 0
    # Iterating through string characters is a fundamental operation
    for _ in some_string:
        count = count + 1
    return count

def append_to_list(original_list, item):
    """
    Manually appends an item to a list by creating a new list.
    This simulates appending without using the '.append()' method.
    """
    new_list = []
    idx = 0
    while idx < get_list_length(original_list):
        new_list = new_list + [original_list[idx]] # Concatenate lists
        idx = idx + 1
    new_list = new_list + [item] # Add the new item
    return new_list

def concatenate_strings(s1, s2):
    """Manually concatenates two strings using the '+' operator."""
    # The '+' operator for strings is a fundamental operation in Python,
    # similar to strcat in C.
    return s1 + s2

def get_max_int_value():
    """Returns a sufficiently large integer to simulate infinity."""
    return 999999999999999 # A large number to represent effectively infinite cost

def print_optimal_parenthesization(s_table, i, j):
    """
    Recursively prints the optimal parenthesization of the matrix chain
    using the s_table (split points table).
    """
    if i == j:
        # Base case: A single matrix, just print its name (e.g., A1, A2)
        print("A", end='')
        print(i, end='')
    else:
        # Recursive step: Print parentheses and recurse for sub-chains
        print("(", end='')
        split_point = s_table[i][j] # Get the optimal split point for this chain
        
        # Recursively print the left sub-chain
        print_optimal_parenthesization(s_table, i, split_point)
        # Recursively print the right sub-chain
        print_optimal_parenthesization(s_table, split_point + 1, j) 
        print(")", end='')
matrix_chain_multiplication()