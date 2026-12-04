
my_dict = {}
while True:
    key = input("Enter a key(or 'q' to quit):")
    if key == 'q':
        break
    value = input("Enter a value:")
    my_dict[key]= value

sorted_dict = dict(sorted(my_dict.items()))
print(sorted_dict)
sorted_dict = dict(sorted(my_dict.items(),reverse=True))
print(sorted_dict)
print(dict(my_dict.items()))
import operator
# print(f"sorted by value: {dict(sorted(my_dict.items(),key = lambda item: item[1]))}")
print(f"sorted by value: {dict(sorted(my_dict.items(),key = operator.itemgetter(1),reverse = True))}")