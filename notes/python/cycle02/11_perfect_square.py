
import math

a = int(input("Enter a four-digit number:"))
b = int(input("Enter a four-digit number:"))

result = []
if a < 1000 or b > 9999 or a > b:
    print("Please enter a valid four-digit number")
else:
    perfect_squares = []
    for num in range(a,b+1):
        root = int(num**0.5)
        if root*root == num:
            if all(int(digit) % 2 == 0 for digit in str(num)):
                perfect_squares.append(num)
    if perfect_squares:
        print(f"perfect squares between {a} and {b} are :{perfect_squares}")
# for num in range(min(1000,a),min(9999,b)+1):
#    if math.isqrt(num)**2 == num:
#      if all(int(digit) % 2 == 0 for digit in str(num)):
#         result.append(num)
# print(f"perfect squares between {a} and {b} are :{result}")