# Count frequency of elements in a string
text = input("Enter a string or list elements separated by space: ")

if " " in text:  # treat as list
    elements = text.split()
else:  # treat as string
    elements = list(text)

freq = {}
for item in elements:
    freq[item] = freq.get(item, 0) + 1

print("Frequency of each element:", freq)

# ------------------------------
# Shortest Way (string):
# from collections import Counter; print(Counter(text))
