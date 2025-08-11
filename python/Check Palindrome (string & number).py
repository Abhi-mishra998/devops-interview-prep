# Palindrome check for string
text = input("Enter a string: ")
if text == text[::-1]:
    print(f"'{text}' is a Palindrome")
else:
    print(f"'{text}' is Not a Palindrome")

# Palindrome check for number
num = int(input("Enter a number: "))
if str(num) == str(num)[::-1]:
    print(f"{num} is a Palindrome number")
else:
    print(f"{num} is Not a Palindrome number")

# ------------------------------
# Shortest Way:
# print("Palindrome" if text == text[::-1] else "Not Palindrome")
