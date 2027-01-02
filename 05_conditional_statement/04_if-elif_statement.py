# Number Classification           -- Begineer

number =  int(input("Enter the number :"))

if number > 0 :
    print("number is positive")
elif number < 0 :
    print("number is negative")
else :
    print("number is zero itself")

# Age Classifiation 

age = int(input("Enter your age :"))

if age < 18 :
    print("you are child")
elif age > 18 :
    print("you are adult")
else:
    print("you are teenager")

# Student Grading System          -- intermediate

marks = int(input("Enter your marks :"))

if marks >=90 and marks <=100 :
    print("you got A grade")
elif marks >= 75 and marks <=85 :
    print("You got a B grade ")
elif marks >=60 and marks <= 74 :
    print("You got a C grade")
elif marks >=40 and marks <=59 :
    print("You got a D grade ")
else :
    print("You are fail")

#Electricity Bill Classification 

vots = int(input("Enter your electricity vots :"))

if vots >= 300 :
    print("High Consumption")
elif vots >=101 and vots <=300 :
    print("Medium Consumption")
elif vots >= 0 and vots <= 100 :
    print("Low Consumption")
else :
    print("inavlid unit")

#Traffice signal 

signal =str(input("Enter the signal color")).lower()

if signal == "red":
    print("Stop")
elif signal == "green":
    print("GO")
elif signal == "yellow":
    print("Wait")
else:
    print("invalid Signal")

