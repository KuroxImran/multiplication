# Function to generate multiplication table
def multiplication_table(number):
    for i in range(1, 11):  # Loop from 1 to 10
        print(f"{number} x {i} = {number * i}")  # Print the multiplication

# Input: Get the number from the user
num = int(input("Enter a number to generate its multiplication table: "))

# Generate the multiplication table
multiplication_table(num)