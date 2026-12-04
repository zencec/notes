# str = "Hai my name is name"
# words = str.lower().split()
# word_counts = {}
# for word in words:
#     word_counts[word] = word_counts.get(word, 0) + 1

# print(word_counts)

from collections import Counter

text = input("Enter a line of text: ")

# Convert to lowercase and split into words
words = text.lower().split()
word_counts = Counter(words)

for word, count in word_counts.items():
    print(f"{word}: {count}")
