# names = ["Alice", "Bob", "Amanda", "David"]

# total_a = sum(name.lower().count('a') for name in names)

# print("Total occurrences of 'a':", total_a)  # Output: 4

names = ["Alice", "Bob", "Amanda", "David"]
count = 0

for name in names:
    count += name.lower().count('a')

print("Total occurrences of 'a':", count)  # Output: 4
