#add the values in odd and even 


# num=int(input("enter a number"))
# num_2=int(input("enter a number"))


# if(num%2==0) or (num_2%2==0):
#     if (num%2==0):
#         evenlst.append(num)
#     else:
#         evenlst.append(num_2)

# elif (num%2!=0) or (num_2%2!=0):
#     if (num%2!=0):
#         oddlst.append(num)
#     else:
#         oddlst.append(num_2)

# print("Even number list: ",evenlst)
# print("Odd number list: ",oddlst)


# numbers = [1,2,3,4,5]

evenlst=[]
oddlst=[]
# num=int(input("enter a number"))
# num_2=int(input("enter a number"))

numbers = []
# for i in range(10):
#     intput_user = int(input("Enter a Number "))
#     numbers.append(intput_user)


num_1= input("enter a number")
numbers = list(num_1)
numbers = [int(i) for i in numbers]
print(numbers)
for i in numbers:
    if i%2==0:
        evenlst.append(i)
    else:
        oddlst.append(i)
print("Even List: ", evenlst)
print("Odd List: ", oddlst)