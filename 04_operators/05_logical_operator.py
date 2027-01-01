#Login Validation 

username = str(input("Enter your username :"))
password = str(input("Enter your password :"))

valid_username = username == "Admin"
valid_passoword = password == "meenakshi2334"

login_Sucess = valid_username and valid_passoword 

if login_Sucess:
    print("result :", login_Sucess)
else :
    print("invalid credentials")

#Voting Eligibility

name = str(input("Enter your name :"))
age = int(input("Enter your age :"))
citizenship = str(input("Enter your citizenship :"))

result = age >=18 and citizenship == "indian"

if result == True :
    print("you are eligible to vote")
else :
    print("you are not eligible for vote")

#Scholarship Eligibility 

marks = int(input("Enter your current marks :"))
Annual_income = int(input("Enter your family annual income :"))

result = marks >=80 and Annual_income <= 50000

if result == True :
    print("you are eligible to scholarship proceed your application ")
else :
    print("we are sorry to tell you that your marks and annual income is not eligible for the further application")

