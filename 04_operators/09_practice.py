# calculator with the help of python

print("Simple Calculator")

print("1. addtion")
print("2. Susbstarction")
print("3. multiplication")
print("4. division")
print("5. floor division")
print("6. module")
print("7. power")

choice = int(input("enter your choice"))

a= float(input("Enter first number :"))
b= float(input("Enter second number :"))

if choice == 1 :
    print("Result", a+b)

elif choice == 2 :
    print("Result",a-b)
elif choice == 3 :
    print("Result", a*b)
elif choice == 4 :
    print("Result", a/b)
elif choice == 5 :
    print("Result", a//b)
elif choice == 6 :
    print("Result", a%b)
elif choice == 7 :
    print("Result" , a^b)
else :
    print("invalid choice")

# Area of the circle 

import math 

radius = float(input("enter the radius :"))
area = math.pi * radius ** 2
print("Area of a circle :" ,area)

# checking password with the comparison operator 
current_password = str(input("Enter the current password :"))
change_password  = str(input("Enter the change password :"))

# check both password is matched 

if current_password == change_password :
    print("password is changed successfully")
else :
    print("password is inavalid")

#ch3ck weather a number is between 100-500 

num = int(input("Enter the number"))

if num == 100 <= num <=500 :
    print("number is between these", yes)
else :
    print("number is not belong them")

