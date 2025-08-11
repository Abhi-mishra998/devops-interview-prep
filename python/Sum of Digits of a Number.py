# Sum of digits using loop
num = int(input("Enter a number: "))
total = 0
for digit in str(num):
    total += int(digit)
print(f"Sum of digits: {total}")

# ------------------------------
# Shortest Way:
# print(sum(map(int, str(num))))
