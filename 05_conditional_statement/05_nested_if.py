#ATM Withdrwal machine 

pin = int(input("Enter your pin"))
balance = 5000

if pin == 2006:
    amount =int(input("Enter the amount"))

    if amount <= balance :
        print("withdrawl suceesful")
        print("remaining balance :", balance-amount)
    else:
        print("insuffient amount")
else :
    print("Invalid PIN")

#driving licence eligibbility system 

age = int(input("Enter your age :"))

if age > 18 :
    id = str(input("Enter your id")) .lower()
    if id ==  :
        print("You are eligible to drive")
    else :
        print("you are not eligible")
else :
    print("Age must be at least  18")