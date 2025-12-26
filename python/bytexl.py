# a,b,c = map(int, input().split())

# if a<=0 or b<=0 or c<=0 or (a+b+c)!=180:
#     print("Invalid")
# else:
#     if a<90 and b<90 and c<90:
#         print("Acute")
#     elif a==90 or b==90 or c==90:
#         print("Right")
#     elif a>90 or b>90 or c>90:
#         print("Obtuse")
#     else:
#       print("Invalid")


# n,s=input().split()
# n=int(n)
# if s=="inc":
#     print(n+1)
# elif s=="dec":
#     print(n-1)


# n=int(input())
# if n%5==0 and (n%25==0 or n%125==0):
#     print("Special Number")
# else:
#     print("Not a Special Number")


# n=int(input())
# s=0
# for i in range(3,n+1,3):
#         s=s+i
# print(s)


# a,b,op=input().split()
# a=int(a)
# b=int(b)
# if op=="+":
#     print(a+b)
# elif op=="-":
#     print(a-b)
# elif op=="*":
#     print(a*b)
# elif (op=="/" or op=="%") and b==0:
#     print("Error! Division by zero")
# elif  op=="/":
#     print(a/b)
# elif op=="%":
#     print(a%b)
# else:
#     print("Invalid Operator")

'''
WAP to check weather a given number can be represented as sum of two prime 
no's or not if Yes print all such pairs.
34
2,3,5,7,11,13,17,19
'''

# def is_prime(num):
#     for i in range(2, num//2+1):
#         if num%i==0:
#             return False
#     return True

# n=int(input())
# for j in range(2, n//2+1):
#     if is_prime(j) and is_prime(n-j):
#         print(j,"+",n-j)



# n=int(input())
# s=0
# while(n>0):
#     s=s+n
#     n=n-1
# print(s)

"""
WAP to print the total no of ways in which n no of people can be seated 
r no of seats.
"""

# def fact(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*fact(n-1)
# n,r=map(int, input().split())
# print(fact(n)//fact(n-r))


# expr = "3*(5+2)"
# print(eval(expr))
# print(eval("[i*i for i in range(5)]"))
# print(eval("a + b", {"a": 10, "b": 20}))

##Input format:
# a=eval(input())
# print(a)
# b=list(map(int,input().split()))
# c=[]
# for i in range(5):
#     x=int(input())
#     c.append(x)
# print(c)

# a=list(map(int,input().split()))
# print(max(a))

# a=list(map(int, input().split()))
# b=int(input())
# print(a[b])


# a=list(map(int, input().split()))
# b,c=map(int, input().split())
# for i in a[b:c]:
#     print(i,end=' ')
#                OR

# a=list(map(int, input().split()))
# b,c=map(int, input().split())
# for i in range(b,c):
#     print(a[i],end=' ')

# l=list(map(int, input().split()))
# print(l)
# p=int(input())
# v=int(input())
# l[p]=v
# for i in l:
#     print(i,end=" ")

# a=list(map(int, input().split()))
# b=[]
# for i in range(1,len(a)):
#     if (a[i-1]-a[i])>=5:
#         b.append(a[i])
# print(b)

"""
WAP to find sum of all element present at odd indexes of given list where 
indeing is consider as 1-ways indeing.
"""
a=list(map(int,input().split()))
# for i in range(0,len(a),2):
#   s=s+a[i]
# print(s)

print(sum([a[i] for i in range(0,len(a),2)]))


"""
WAP to seprate all odd index element from given list and find the second
largest element from that.
"""
# a=list(map(int,input().split()))
# nl=[]
# for i in range(0,len(a),2):
#   nl.append(a[i])
# nl.sort()
# #print(nl[-2])
# print(nl[len(nl)-2])

"""
WAP to seprate all even indexed element form a given list and
find the second smallest element.
"""
# a=list(map(int,input().split()))
# nl=[]
# for i in range(1,len(a),2):
#   nl.append(a[i])
# nl.sort()
# print(nl[1])

"""
WAP to print m by n pattern numbers where each row should have elements 
from 1 to n.
"""
# m,n=map(int,input().split())
# for i in range(m):
#   for j in range(1,n+1):
#     print(j,end=' ')
#   print()

"""
WAP to print a peramid pattern of numbers of n lines.
"""
# n=int(input())
# for i in range(n-1,0-1,-1):
#   for j in range(1,n-i):
#     print(" ",end=' ')
#   print()
#   for k in range(i+1):
#     print(k+1,end=' ')
#   print()

# l=[]
# for i in range(5):
#     n=int(input())
#     l.append(n)
# print(l)

# https://leetcode.com/problems/merge-two-sorted-lists/
# https://leetcode.com/problems/merge-k-sorted-lists/description/?envType=problem-list-v2&envId=linked-list
# https://leetcode.com/problems/merge-two-sorted-lists/description/


