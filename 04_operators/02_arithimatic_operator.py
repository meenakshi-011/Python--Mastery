a = 30
b = 50

print("addition", a+b)
print("substarction", a-b)
print("multiplication", a*b)
print("Division", a/b)
print("Floor division", a//b)
print("module", a%b)
print("exponentiation", a ** b)

#Real-world practical – Shopping Bill

product_price = 250
quantity = 4
discount = 100

total = product_price * quantity
final_bill = total-discount
print("total", total)
print("final_bill", final_bill)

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