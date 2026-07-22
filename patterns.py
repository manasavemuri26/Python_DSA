# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end=" ")
#     print()

# # right angled triangle
# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

# inverted right angle triangle
# n=5
# for i in range(n):
#     for j in range(n-i):
#         print("*",end=" ")
#     print()

# diamond pattern
# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for k in range(2*i+1):
#         print("*",end=" ")
#     print()
# for i in range(n-2,-1,-1):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for k in range(2*i+1):
#         print("*",end=" ")
#     print()

# # amstrong number
# n=int(input("enter the number:"))#153
# temp = n#temp=153
# sum = 0
# while temp>0:#153
#     digit = temp%10#153%10=3
#     sum = sum + digit**3
#     temp=temp//10
# if sum==n:
#     print(n,"armstrong number")
# else:
#     print("not a armstrong number")

# hollow square pattern
# n=5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# pascals patterns
n=int(input("enter a number:"))
for i in range(n):
    n=1
    for j in range(n-i-1):
        print(" ",end=" ")
    for j in range(i+1):
        print(n,end=" ")
        n = n*(i-j)//(j+1)
    print()