# Fibonacci sequence up to n terms

n = int(input("Enter number of terms: "))
a, b = 0, 1

for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b

# ------------------------------
# Shortest Way (list comprehension):
# print([0, 1] + [sum([0, 1][i-2:i]) for i in range(2, n)])  # less readable
