# f = c*9/5 + 32
# c = (f - 32) * 5/9

# def CToF():
#   a = int(input("Enter the scale number (1.Celcius/2.Ferhenheite): "))
#   if (a == 1):
#     c = int(input("Enter temp in celcius: "))
#     f = (c * 9/5) + 32
#     print("Temp in Fahrenheit is: ",f)
#   elif (a == 2):
#     f = int(input("Enter temp in Fahrenheit: "))
#     c = (f - 32) * 5/9
#     print("Temp in Celcius is: ",c)
#   else:
#     print("Invalid input")
    
# CToF()

#pattern
# 0 1 2 3 4
# for(int i=0;i<n;i++)
# for i in range(n)
#  0 -> n-1

# n = 7
# for i in range(n):# 0 -> n-1
#   for j in range(i,-1,-1): # i -> 0 , i = i-1
#     print(2**j,end=" ")
#   print()



# def mean(lst) : 
#     t = sum(lst)
#     x = len(lst)
#     ans = t/x
#     return ans

# def med(lst) :
#     slst = sorted(lst)
#     x = len(slst)
#     if x%2 == 1:
#         ans = slst[(x+1)//2 ]
#         return ans
#     else:
#         ans = (slst[x//2]+slst[(x//2)+1])
#         ansd = ans/2
#         return ansd

# lst = []

# n = int(input("Enter number of elements : "))

# for i in range(n):
#     ele = int(input())
#     lst.append(ele)  

# z = mean(lst)
# q = med(lst)
# print("mean is ", z)
# print("median is", q)


# n = 7
# for i in range(n+1):# 0 -> n
#   for j in range(n-i): # n -> 0   
#     print(" ",end="") #spaces
#   for j in range(i): # 0 -> i
#     print(j+1,end=" ")
#   print()

# str = input("Enter the string : ")
# n = len(str)
# if n <= 2:
#   print(str+"is not applicable")
# else:
#   print(str[1:n-1])

# str = input("Enter the string : ")
# n = len(str)
# print(str[0] + str[n//2] + str[n-1])

# h e l l o  n->5
# 0 1 2 3 4

# m a r k r o v
# 0 1 2 3 4 5 6

# m  k  v
# 0  3  6
# n/2 -> float 3/2= 1.5
# n//2 -> int 3//2 = 1

# s1 = input("Enter 1st string : ")
# s2 = input("Enter 2nd string : ")
# print(s1[0:len(s1)//2] + s2 + s1[len(s1)//2: len(s1)])

# h e l l o w
# 0 1 2 3 4 5

# hel low
# m a r r o w e d
# 0 1 2 3 4 5 6 7

# marr owed

# bye
# hel + bye + low

li = list(map(int,input("Enter list : ").split()))
print(li)
