# Python Operators

## 1. Introduction

Operators are symbols or keywords used to perform operations on variables and values.

Example:

```python
a = 10
b = 5

print(a + b)
```

Output:

```text
15
```

- `a` and `b` are operands.
- `+` is an operator.

## 2. Types of Python Operators

1. Arithmetic Operators
2. Comparison Operators
3. Assignment Operators
4. Logical Operators
5. Bitwise Operators
6. Identity Operators
7. Membership Operators

---

# 3. Arithmetic Operators

Arithmetic operators are used to perform mathematical calculations.

## List of Arithmetic Operators

| Operator | Description | Example | Output |
|----------|-------------|---------|--------|
| + | Addition | 10 + 5 | 15 |
| - | Subtraction | 10 - 5 | 5 |
| * | Multiplication | 10 * 5 | 50 |
| / | Division | 10 / 5 | 2.0 |
| // | Floor Division | 10 // 3 | 3 |
| % | Modulus | 10 % 3 | 1 |
| ** | Exponentiation | 2 ** 3 | 8 |

## 3.1 Addition (+)

Adds two values.

```python
a = 20
b = 10

print(a + b)
```

Output: 30

## 3.2 Subtraction (-)

Subtracts one value from another.

```python
a = 20
b = 10

print(a - b)
```

Output: 10

## 3.3 Multiplication (*)

Multiplies two values.

```python
a = 20
b = 10

print(a * b)
```

Output: 200

## 3.4 Division (/)

Divides one number by another.

```python
print(10 / 3)
```

Output: 3.3333333333333335

Division of integers using `/` returns a float.

## 3.5 Floor Division (//)

Returns the quotient rounded down toward negative infinity.

```python
print(10 // 3)
print(-7 // 2)
```

Output:

```text
3
-4
```

## 3.6 Modulus (%)

Returns the remainder after division.

```python
print(10 % 3)
```

Output: 1

Applications:
- Checking even and odd numbers
- Finding remainders
- Time calculations

## 3.7 Exponentiation (**)

Raises a number to a power.

```python
print(2 ** 3)
```

Output: 8

## Real-world Applications

- Shopping bill calculator
- Area of a circle
- Simple interest calculator
- Temperature conversion
- Calculator application

---

# 4. Comparison Operators

Comparison operators compare two values and return a Boolean result.

The result is either:
- True
- False

## List of Comparison Operators

| Operator | Description | Example | Output |
|----------|-------------|---------|--------|
| == | Equal to | 10 == 5 | False |
| != | Not equal to | 10 != 5 | True |
| > | Greater than | 10 > 5 | True |
| < | Less than | 10 < 5 | False |
| >= | Greater than or equal to | 10 >= 10 | True |
| <= | Less than or equal to | 5 <= 10 | True |

## 4.1 Equal To (==)

Checks whether two values are equal.

```python
a = 10
b = 10

print(a == b)
```

Output: True

## 4.2 Not Equal To (!=)

Checks whether two values are different.

```python
print(10 != 20)
```

Output: True

## 4.3 Greater Than (>)

```python
print(20 > 10)
```

Output: True

## 4.4 Less Than (<)

```python
print(20 < 10)
```

Output: False

## 4.5 Greater Than or Equal To (>=)

```python
print(20 >= 20)
```

Output: True

## 4.6 Less Than or Equal To (<=)

```python
print(15 <= 20)
```

Output: True

## 4.7 Chained Comparison

Python allows multiple comparisons in a single expression.

```python
age = 20

print(18 <= age <= 60)
```

Output: True

## Real-world Applications

- Voting eligibility
- Exam passing criteria
- Password comparison
- Shopping budget checking
- Age verification

---

# 5. Assignment Operators

Assignment operators are used to assign or update values in variables.

## List of Assignment Operators

| Operator | Description | Example |
|----------|-------------|---------|
| = | Assignment | a = 10 |
| += | Addition assignment | a += 5 |
| -= | Subtraction assignment | a -= 5 |
| *= | Multiplication assignment | a *= 5 |
| /= | Division assignment | a /= 5 |
| //= | Floor division assignment | a //= 5 |
| %= | Modulus assignment | a %= 5 |
| **= | Power assignment | a **= 5 |
| &= | Bitwise AND assignment | a &= 5 |
| \|= | Bitwise OR assignment | a \|= 5 |
| ^= | Bitwise XOR assignment | a ^= 5 |
| <<= | Left shift assignment | a <<= 2 |
| >>= | Right shift assignment | a >>= 2 |

## 5.1 Assignment (=)

Assigns a value to a variable.

```python
a = 10

print(a)
```

Output: 10

## 5.2 Addition Assignment (+=)

```python
a = 10
a += 5

print(a)
```

Equivalent for numbers:

```python
a = a + 5
```

Output: 15

## 5.3 Subtraction Assignment (-=)

```python
a = 10
a -= 3

print(a)
```

Output: 7

## 5.4 Multiplication Assignment (*=)

```python
a = 10
a *= 3

print(a)
```

Output: 30

## 5.5 Division Assignment (/=)

```python
a = 10
a /= 2

print(a)
```

Output: 5.0

## 5.6 Floor Division Assignment (//=)

```python
a = 10
a //= 3

print(a)
```

Output: 3

## 5.7 Modulus Assignment (%=)

```python
a = 10
a %= 3

print(a)
```

Output: 1

## 5.8 Power Assignment (**=)

```python
a = 2
a **= 3

print(a)
```

Output: 8

## Real-world Applications

- Updating bank balances
- Shopping cart totals
- Score tracking
- Counting iterations
- Inventory management

---

# 6. Logical Operators

Logical operators combine or reverse logical conditions.

Python has three logical operators:

1. and
2. or
3. not

## 6.1 AND Operator

Returns True when both Boolean conditions are True.

| A | B | A and B |
|---|---|---------|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

Example:

```python
age = 20
citizen = True

eligible = age >= 18 and citizen

print(eligible)
```

Output: True

## 6.2 OR Operator

Returns True when at least one Boolean condition is True.

| A | B | A or B |
|---|---|--------|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

Example:

```python
is_admin = False
is_manager = True

access = is_admin or is_manager

print(access)
```

Output: True

## 6.3 NOT Operator

Reverses the Boolean value.

| A | not A |
|---|-------|
| True | False |
| False | True |

Example:

```python
is_logged_in = False

print(not is_logged_in)
```

Output: True

## 6.4 Combining Logical Operators

```python
age = 21
income = 30000

eligible = age >= 18 and income >= 25000

print(eligible)
```

Output: True

## 6.5 Short-Circuit Evaluation

Python may skip evaluating the second expression when the result is already determined.

```python
print(False and 10 / 0)
print(True or 10 / 0)
```

Output:

```text
False
True
```

No division error occurs because the second expression is skipped.

Note: `and` and `or` can also return non-Boolean operands.

```python
print(0 or 100)
```

Output: 100

## Real-world Applications

- Login validation
- User permissions
- Eligibility checking
- Discount conditions
- Form validation

---

# 7. Bitwise Operators

Bitwise operators perform operations on the binary representation of integers.

Example:

```text
5 = 0101
3 = 0011
```

## List of Bitwise Operators

| Operator | Description |
|----------|-------------|
| & | Bitwise AND |
| \| | Bitwise OR |
| ^ | Bitwise XOR |
| ~ | Bitwise NOT |
| << | Left Shift |
| >> | Right Shift |

## 7.1 Bitwise AND (&)

Returns 1 when both corresponding bits are 1.

```text
  0101
& 0011
------
  0001
```

```python
print(5 & 3)
```

Output: 1

## 7.2 Bitwise OR (|)

Returns 1 when at least one corresponding bit is 1.

```text
  0101
| 0011
------
  0111
```

```python
print(5 | 3)
```

Output: 7

## 7.3 Bitwise XOR (^)

Returns 1 when corresponding bits are different.

```text
  0101
^ 0011
------
  0110
```

```python
print(5 ^ 3)
```

Output: 6

## 7.4 Bitwise NOT (~)

Inverts the bits of an integer.

```python
print(~5)
```

Output: -6

For Python integers:

```text
~n = -(n + 1)
```

## 7.5 Left Shift (<<)

Shifts bits to the left.

```text
5       = 0101
5 << 1  = 1010
```

```python
print(5 << 1)
```

Output: 10

Left shifting by n positions is equivalent to multiplying by 2**n.

## 7.6 Right Shift (>>)

Shifts bits to the right.

```text
5       = 0101
5 >> 1  = 0010
```

```python
print(5 >> 1)
```

Output: 2

Right shifting by n positions is equivalent to floor division by 2**n.

## Real-world Applications

- Bit flags
- Permissions
- Data compression
- Low-level programming
- Binary data processing

---

# 8. Identity Operators

Identity operators check whether two variables refer to the same object in memory.

## Types of Identity Operators

| Operator | Description |
|----------|-------------|
| is | Checks whether objects are identical |
| is not | Checks whether objects are different |

## 8.1 IS Operator

```python
a = [1, 2, 3]
b = a

print(a is b)
```

Output: True

Both variables refer to the same list object.

## 8.2 IS NOT Operator

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a is not b)
```

Output: True

Both lists contain the same values but are separate objects.

## 8.3 Difference Between == and is

```python
a = [10, 20]
b = [10, 20]

print(a == b)
print(a is b)
```

Output:

```text
True
False
```

- `==` compares values.
- `is` compares object identity.

## 8.4 Checking None

```python
result = None

print(result is None)
```

Output: True

Use `is None` to check whether a value is None.

## Real-world Applications

- Checking None
- Object reference checking
- Understanding mutable objects
- Object management

---

# 9. Membership Operators

Membership operators check whether a value exists inside a sequence or collection.

## Types of Membership Operators

| Operator | Description |
|----------|-------------|
| in | Checks whether a value exists |
| not in | Checks whether a value does not exist |

## 9.1 IN Operator

```python
numbers = [10, 20, 30, 40]

print(20 in numbers)
```

Output: True

## 9.2 NOT IN Operator

```python
numbers = [10, 20, 30, 40]

print(50 not in numbers)
```

Output: True

## 9.3 Membership in Strings

```python
name = "Python Mastery"

print("Python" in name)
print("Java" in name)
```

Output:

```text
True
False
```

String membership is case-sensitive.

## 9.4 Membership in Tuples

```python
numbers = (10, 20, 30)

print(20 in numbers)
```

Output: True

## 9.5 Membership in Sets

```python
numbers = {10, 20, 30}

print(40 not in numbers)
```

Output: True

## 9.6 Membership in Dictionaries

By default, membership checks dictionary keys.

```python
student = {
    "name": "Meenakshi",
    "age": 20
}

print("name" in student)
print("Meenakshi" in student)
```

Output:

```text
True
False
```

To check values:

```python
print("Meenakshi" in student.values())
```

Output: True

## Real-world Applications

- Searching usernames
- Checking product availability
- Searching lists
- Keyword detection
- Checking registered users

---

# 10. Operator Precedence

Operator precedence determines the order in which operations are evaluated.

Common operators from higher to lower precedence:

| Priority | Operator |
|----------|----------|
| 1 | Parentheses () |
| 2 | Exponentiation ** |
| 3 | Unary +, -, ~ |
| 4 | *, /, //, % |
| 5 | +, - |
| 6 | <<, >> |
| 7 | & |
| 8 | ^ |
| 9 | \| |
| 10 | Comparisons, identity, membership |
| 11 | not |
| 12 | and |
| 13 | or |

## Example 1

```python
result = 10 + 5 * 2

print(result)
```

Output: 20

Multiplication is performed before addition.

## Example 2

```python
result = (10 + 5) * 2

print(result)
```

Output: 30

## Example 3

```python
print(2 ** 3 ** 2)
```

Output: 512

Exponentiation groups from right to left.

---

# 11. Important Differences

## Assignment vs Comparison

| Assignment (=) | Comparison (==) |
|----------------|-----------------|
| Assigns a value | Compares values |
| a = 10 | a == 10 |

## Logical vs Bitwise Operators

| Logical | Bitwise |
|---------|---------|
| and | & |
| or | \| |
| not | ~ (bitwise inversion) |
| Operates on truth values | Operates on integer bits |

## Division vs Floor Division

| Division (/) | Floor Division (//) |
|--------------|---------------------|
| 10 / 3 | 10 // 3 |
| 3.3333333333333335 | 3 |
| -7 / 2 = -3.5 | -7 // 2 = -4 |

## Equality vs Identity

| == | is |
|----|----|
| Compares values | Compares identity |
| Equality check | Same object check |

---

# 12. Real-world Practical Programs

## 12.1 Area of a Circle

Formula: Area = pi * radius**2

```python
import math

radius = float(input("Enter radius: "))

area = math.pi * radius ** 2

print("Area of circle:", round(area, 2))
```

## 12.2 Shopping Bill Calculator

```python
price = float(input("Enter price: "))
quantity = int(input("Enter quantity: "))
discount = float(input("Enter discount amount: "))

total = price * quantity
final_bill = total - discount

print("Total:", total)
print("Final Bill:", final_bill)
```

## 12.3 Simple Interest Calculator

Formula: SI = (P * R * T) / 100

```python
principal = float(input("Enter principal: "))
rate = float(input("Enter annual rate: "))
time = float(input("Enter time in years: "))

interest = (principal * rate * time) / 100

print("Simple Interest:", interest)
```

## 12.4 Even Number Checker

```python
number = int(input("Enter a number: "))

print("Is even:", number % 2 == 0)
```

## 12.5 Budget Checker

```python
budget = float(input("Enter budget: "))
price = float(input("Enter product price: "))

print("Affordable:", price <= budget)
```

## 12.6 Login Validation

```python
username = input("Enter username: ")
password = input("Enter password: ")

valid = username == "admin" and password == "1234"

print("Login valid:", valid)
```

This is a learning example only, not production authentication.

## 12.7 Updating Account Balance

```python
balance = 5000

deposit = float(input("Enter deposit: "))
balance += deposit

print("Updated Balance:", balance)
```

## 12.8 Product Availability Checker

```python
products = ["Cake", "Pizza", "Burger", "Sandwich"]

product = input("Enter product name: ")

print("Available:", product in products)
```

## 12.9 Celsius to Fahrenheit

Formula: F = (C * 9/5) + 32

```python
celsius = float(input("Enter Celsius: "))

fahrenheit = (celsius * 9 / 5) + 32

print("Fahrenheit:", fahrenheit)
```

## 12.10 Simple Calculator

We will implement the complete menu-based calculator after learning conditional statements.

---

# 13. Common Errors

## 13.1 Division by Zero

```python
print(10 / 0)
```

Error: ZeroDivisionError

## 13.2 Comparing String and Integer

```python
print("10" == 10)
```

Output: False

## 13.3 Incorrect Assignment

```python
# Incorrect
# 10 = a

# Correct
a = 10
```

## 13.4 Using Assignment Instead of Comparison

```python
# Assignment
a = 10

# Comparison
print(a == 10)
```

## 13.5 Input Type Conversion

The input() function always returns a string.

```python
a = input("Enter first number: ")
b = input("Enter second number: ")

print(a + b)
```

Input: 10 and 20

Output: 1020

Correct numeric addition:

```python
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(a + b)
```

Output: 30

---

# 14. Interview Questions and Answers

## Q1. What are operators in Python?

Operators are symbols or keywords used to perform operations on values and variables.

## Q2. What are the seven types of operators?

- Arithmetic
- Comparison
- Assignment
- Logical
- Bitwise
- Identity
- Membership

## Q3. What is the difference between / and //?

`/` performs division.

`//` performs floor division.

## Q4. What is the difference between = and ==?

`=` assigns a value.

`==` compares values.

## Q5. What is the difference between == and is?

`==` checks equality of values.

`is` checks object identity.

## Q6. What is the purpose of the % operator?

It returns the remainder of a division.

## Q7. What is the difference between and and or?

`and` requires both conditions to be truthy.

`or` requires at least one condition to be truthy.

## Q8. What is short-circuit evaluation?

Python stops evaluating a logical expression when its result is already determined.

## Q9. What is operator precedence?

It determines the order in which operators are evaluated.

## Q10. What is the difference between in and not in?

`in` checks whether an element exists.

`not in` checks whether an element does not exist.

## Q11. What is the output?

```python
print(10 // 3)
```

Answer: 3

## Q12. What is the output?

```python
print(-7 // 2)
```

Answer: -4

## Q13. What is the output?

```python
print(2 ** 3 ** 2)
```

Answer: 512

## Q14. What is the output?

```python
print(5 & 3)
```

Answer: 1

## Q15. What is the output?

```python
print(bool(""))
```

Answer: False

## Q16. What is the output?

```python
print(10 == 10.0)
```

Answer: True

## Q17. What is the output?

```python
print("Python" in "Python Mastery")
```

Answer: True

## Q18. What is the output?

```python
a = 10
a += 5
a *= 2

print(a)
```

Answer: 30

## Q19. What is the output?

```python
print(not True)
```

Answer: False

## Q20. What is the output?

```python
print(10 > 5 and 3 < 7)
```

Answer: True

---

# 15. Practice Exercises

## Beginner Level

1. Add two numbers using user input.
2. Subtract two numbers.
3. Multiply two numbers.
4. Find the remainder.
5. Calculate the square and cube of a number.
6. Calculate the area of a rectangle.
7. Calculate the area of a circle.
8. Convert seconds into minutes and remaining seconds.

## Intermediate Level

1. Create a shopping bill calculator.
2. Calculate simple interest.
3. Check whether a number is even.
4. Check whether a number is positive.
5. Check whether a student has passed.
6. Check whether a product is affordable.
7. Check whether a password matches.
8. Check whether a number is between 10 and 100.

## Advanced Level

1. Create a login validation program.
2. Create a product availability checker.
3. Create an account balance updater.
4. Perform all bitwise operations.
5. Compare list equality and identity.
6. Check membership in strings, lists and dictionaries.
7. Create a menu-based calculator after learning conditionals.

---

# 16. Quick Revision

| Operator Type | Purpose |
|---------------|---------|
| Arithmetic | Mathematical calculations |
| Comparison | Compare values |
| Assignment | Assign or update values |
| Logical | Combine conditions |
| Bitwise | Perform binary operations |
| Identity | Check object identity |
| Membership | Check existence |

---

# 17. Learning Outcomes

After completing this topic, I should be able to:

- Perform mathematical calculations.
- Compare values using Boolean expressions.
- Update variables using assignment operators.
- Combine multiple conditions.
- Understand binary operations.
- Differentiate equality and identity.
- Search values in collections.
- Understand operator precedence.
- Build basic real-world Python programs.

---

# 18. Next Topic

Python Conditional Statements

- if statement
- if-else statement
- if-elif-else statement
- Nested if statement
- Real-world projects
- Interview questions