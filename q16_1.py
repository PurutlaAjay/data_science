#take a user name and password from the user and store it in a dictionary
#1. user & password
#2. store some user ID & password and other information
#3. when the user enters the pad if the username does not exist in the dict
#   ask the user to sign up...else print the message that us
data = {'naresh475@gmail.com':"naresh123", 'chintu284@gmail.com':"chintu123"}
user = input('enter the email id: ')
password =input('enter the password:')
if data.get(user)==None:
   print('the user details does not exist')
   x=input("Dou you want to sign up")
   if(x=="yes"):
      newid=input("Enter the username ")
      newpwd=input("Enter the password")
      data[newid]=newpwd
      print(data)
   else:
      print("Exited succesfully")

else:
   print('your details are present')
   print(data.get(user))

