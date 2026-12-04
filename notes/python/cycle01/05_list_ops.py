list1 = list(map(int,input("Enter the numbers seperated by space:").split()))
list2 = list(map(int,input("Enter the numbers seperated by space:").split()))

if len(list1) == len(list2):
    print("The two lists are of equal length.")
else:
    print("The two lists are not of equal length.")

if sum(list1) == sum(list2):
    print("The two lists have the same sum.")
else:
    print("The Two lists do not have the same sum.")

common_elements = set(list1) & set(list2)
if common_elements:
    print("Common elements:", common_elements)
else:
    print("No common elements found.")