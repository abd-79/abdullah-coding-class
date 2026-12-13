# Python program  to print a str pattern based on the number of rows specified by the user

# get the number of rows from user 
n = int (input("Enter the number of rows: "))

for i in range(1, n+1): # Outer loop for each
    for j in range(i): # Inner lop for each coulumnin the row
        # Print star, end with space instead of new line
        print('*', end=' ')

    # After each row ,print a new line 
    print()