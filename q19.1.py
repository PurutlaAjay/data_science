# 1.write the programs to store the odd numbers from o to 100
a=0
b=[]
while a<=100:
    if (a%2!=0):
        b.append(a)    
        a=a+1
    else:
        a=a+1

print(b)

# 2.
a=1
b=[]
while a<=100:
    if a%2!=0:
        b[a] =a**2
        a=a+1
    else:
        a=a+1
print(b)
# 3.
val=int(input("enter the value:"))
a=0
def fun(a):
   while a<10:
    print(val,'*',a,'=',val*a)
    a=a+1

fun(a)