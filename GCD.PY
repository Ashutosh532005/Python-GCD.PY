#To write a Python program to find GCD of two numbers.
# Function to find GCD
def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Input two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Find GCD
gcd = find_gcd(num1, num2)

# Display result
print(f"The GCD of {num1} and {num2} is {gcd}")
