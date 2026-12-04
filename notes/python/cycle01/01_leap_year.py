from datetime import datetime

user_input= input("Enter the year (default:2026)  ").strip() 

year1= int(user_input) if user_input else datetime.now().year

print(year1)

year2 = int(input("Enter the year upto you want to find leap years "))

for year in range(year1,year2+1):
    if((year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)):
        print(year)