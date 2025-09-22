#n = input("Enter a string : ")
#print(n[1:-1])

a = input("Enter 1st string : ")
b = input("Enter 2nd string : ")
# s1 = (a[0]+a[len(a)//2]+a[len(a)-1])
# s2 = (b[0]+b[len(b)//2]+b[len(b)-1])
# s = s1+s2
s1 = a[0:len(a)//2]
s2 = a[len(a)//2:len(a)]  
print(s1+b+s2)
