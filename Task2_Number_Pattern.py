# Get number of rows for the patterns
rows = int(input("Enter number of rows: "))

# Pattern 1: Right-angled Triangle
print("\nPattern 1: Right-angled Triangle")
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()  # Newline after each row

# Pattern 2: Pyramid
print("\nPattern 2: Pyramid")
for i in range(1, rows + 1):
    # Print leading spaces to center the pyramid
    print("  " * (rows - i), end="")
    
    # Print increasing numbers
    for j in range(1, i + 1):
        print(j, end=" ")
    
    # Print decreasing numbers (excluding the middle number)
    for j in range(i - 1, 0, -1):
        print(j, end=" ")
    
    print()  # Newline after each row

# Pattern 3: Inverted Pyramid
print("\nPattern 3: Inverted Pyramid")
for i in range(rows, 0, -1):
    # Print leading spaces to align the inverted pyramid
    print("  " * (rows - i), end="")
    
    # Print increasing numbers
    for j in range(1, i + 1):
        print(j, end=" ")
    
    print()  # Newline after each row
