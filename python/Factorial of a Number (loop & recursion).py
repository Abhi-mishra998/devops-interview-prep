# Factorial using loop
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print(f"Factorial of {num} is {fact}")

# Factorial using recursion
def factorial(n):
    return 1 if n == 0 or n == 1 else n * factorial(n - 1)

print(f"Factorial (recursion) of {num} is {factorial(num)}")

# ------------------------------
# Shortest Way (using math module):
# import math; print(math.factorial(num))
