# Second largest number in a list
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
numbers = list(set(numbers))  # remove duplicates
numbers.sort(reverse=True)
if len(numbers) >= 2:
    print(f"Second largest number: {numbers[1]}")
else:
    print("Not enough unique numbers to find second largest")

# ------------------------------
# Shortest Way:
# print(sorted(set(numbers))[-2])
