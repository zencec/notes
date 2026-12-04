n = int(input("enter the number of terms:"))
# if n<=0:
#     print(f"the fibonacci series is not for {n}terms")

# else:
#     first = 0
#     second = 1
#     print(f"fibanacci series for {n} terms is:")
#     print(first,end = " ")

#     if n>1:
#         print(second,end = " ")
#     for i in range (2,n):
#         next = first + second
#         print(next,end = " ")
#         first = second 
#         second = next
a,b = 0,1
for _ in range(n):
    print(a,end = " ")
    
    a,b = b,a+b

