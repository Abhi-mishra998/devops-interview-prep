# Largest and smallest number in a list
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
print(f"Largest number: {max(numbers)}")
print(f"Smallest number: {min(numbers)}")

# ------------------------------
# Without built-in max/min:
# largest = smallest = numbers[0]
# for num in numbers:
#     if num > largest:
#         largest = num
#     elif num < smallest:
#         smallest = num
# print(f"Largest: {largest}, Smallest: {smallest}")
