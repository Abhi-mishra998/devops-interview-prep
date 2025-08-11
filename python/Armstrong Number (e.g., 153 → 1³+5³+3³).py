# Armstrong number check (153 → 1³ + 5³ + 3³ = 153)
num = int(input("Enter a number: "))
order = len(str(num))
sum_of_powers = sum(int(digit) ** order for digit in str(num))

if num == sum_of_powers:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is Not an Armstrong number")

# ------------------------------
# Shortest Way:
# print("Armstrong" if num == sum(int(d)**len(str(num)) for d in str(num)) else "Not Armstrong")
