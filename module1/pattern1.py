
# PATTERN PRINTING PRACTICE
# Using Nested For Loops

print("========== PATTERN MENU ==========")
print("1. Increasing Triangle")
print("2. Decreasing Triangle")
print("3. Right-Aligned Triangle")
print("4. Centered Pyramid")
print("5. Diamond")

choice = int(input("Enter your choice (1-5): "))
row = int(input("Enter number of rows: "))

if row <= 0:
    print("Please enter a positive number of rows.")

elif choice == 1:

    # Increasing Triangle
    for i in range(1, row + 1):
        for j in range(1, i + 1):
            print("*", end=" ")
        print()

elif choice == 2:

    # Decreasing Triangle
    for i in range(row, 0, -1):
        for j in range(1, i + 1):
            print("*", end=" ")
        print()

elif choice == 3:

    # Right-Aligned Triangle
    for i in range(1, row + 1):
        for k in range(row - i):
            print(" ", end="")
        for j in range(1, i + 1):
            print("*", end=" ")
        print()

elif choice == 4:

    # Centered Pyramid
    for i in range(1, row + 1):
        for k in range(row - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end=" ")
        print()

elif choice == 5:

    # Diamond
    # Upper Pyramid
    for i in range(1, row + 1):
        for k in range(row - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end=" ")
        print()

    # Lower Inverted Pyramid
    for i in range(row - 1, 0, -1):
        for k in range(row - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end=" ")
        print()

else:
    print("Invalid choice!")
