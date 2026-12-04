a = str(input("Enter a string:"))
dict = {}
for char in a:
    dict[char] = dict.get(char,0) + 1
print(f"character frequency in {a} is : {dict}")