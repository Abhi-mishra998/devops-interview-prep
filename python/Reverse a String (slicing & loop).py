# Reverse a string using slicing
text = input("Enter a string: ")
print("Reversed (slicing):", text[::-1])

# Reverse using loop
rev = ""
for char in text:
    rev = char + rev
print("Reversed (loop):", rev)

# ------------------------------
# Shortest Way:
# print(text[::-1])
