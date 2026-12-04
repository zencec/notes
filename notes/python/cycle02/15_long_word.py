a = input("Enter a list of words").split(',')
print(a)
long_len = 0
for w in a:
    w = w.strip()
    print(w)
    curr_len = len(w)
    if curr_len > long_len:
        long_len = curr_len
        long_word = w
print(f"Longestword:'{long_word}' with length{long_len}")