# Program to check if a number is even or odd

num = int(input("Enter a number: "))

# If remainder is 0 when divided by 2 → Even
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")

# ------------------------------
# Shortest Way:
# print(f"{num} is Even" if num % 2 == 0 else f"{num} is Odd")
