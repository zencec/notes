a = str(input("Enter a word or string or whatever you wanted:"))
if(a[-3:] == "ing"):
    str = a[:-3]+"ly"
else:
    str = a+"ing"
    

print(f"The replaced String is {str}")