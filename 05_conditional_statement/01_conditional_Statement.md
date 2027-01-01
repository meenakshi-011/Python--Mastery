# Python Conditional Statements

## 1. What are Conditional Statements?

Conditional statements are used to make decisions in a Python program based on specific conditions.

They allow a program to execute different blocks of code depending on whether a condition is `True` or `False`.

**Real-life example:**

- If it is raining, take an umbrella.
- Otherwise, do not take an umbrella.

Similarly, Python checks conditions and executes the appropriate code.

**Syntax:**

```python
if condition:
    # Code executes when condition is True
```

---

## 2. Why do we use Conditional Statements?

Conditional statements are useful for:

1. Checking login credentials.
2. Checking voting eligibility.
3. Calculating student grades.
4. Checking account balances.
5. Applying discounts.
6. Validating user input.
7. Making decisions in real-world applications.

---

## 3. Types of Conditional Statements in Python

Python provides four main ways to implement conditional logic:

| Statement | Purpose |
|---|---|
| `if` | Executes code when a condition is True. |
| `if-else` | Executes one block if True and another if False. |
| `if-elif-else` | Checks multiple conditions. |
| Nested if | Places one if statement inside another if statement. |

---

# 4. The if Statement

The `if` statement executes a block of code only when the given condition is True.

### Syntax

```python
if condition:
    statement
```

### Example

```python
age = 20

if age >= 18:
    print("You are eligible to vote.")
```

**Output:**

```text
You are eligible to vote.
```

### Explanation

- Python checks whether `age >= 18`.
- If the condition is True, the indented statement executes.
- If the condition is False, the statement is skipped.

### Important Points

- An `if` statement must have a condition.
- A colon (`:`) is required after the condition.
- The code inside the if block must be indented.
- Python generally uses four spaces for indentation.

---

# 5. The if-else Statement

The `if-else` statement is used when we want to execute one block of code if a condition is True and another block if it is False.

### Syntax

```python
if condition:
    statement_if_true
else:
    statement_if_false
```

### Example

```python
age = 16

if age >= 18:
    print("Eligible to vote.")
else:
    print("Not eligible to vote.")
```

**Output:**

```text
Not eligible to vote.
```

### Explanation

- If the condition is True, the if block executes.
- If the condition is False, the else block executes.
- Only one of these two blocks executes.

### Real-world applications

- Login success or failure.
- Pass or fail result.
- Sufficient or insufficient bank balance.
- Eligible or not eligible.
- Product available or unavailable.

---

# 6. The if-elif-else Statement

The `if-elif-else` statement is used when we need to check multiple conditions.

`elif` means "else if".

Python checks conditions from top to bottom. The first True condition executes, and the remaining conditions are skipped.

### Syntax

```python
if condition1:
    statement1

elif condition2:
    statement2

elif condition3:
    statement3

else:
    default_statement
```

### Example: Student Grade Calculator

```python
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 60:
    print("Grade C")

elif marks >= 40:
    print("Grade D")

else:
    print("Fail")
```

**Example Output:**

```text
Enter your marks: 82
Grade B
```

### Explanation

1. Python first checks whether marks are greater than or equal to 90.
2. If False, it checks whether marks are greater than or equal to 75.
3. If True, Grade B is printed.
4. The remaining conditions are skipped.

### Important Points

- You can use multiple `elif` statements.
- An `else` statement is optional.
- Only the first matching condition executes.
- Conditions should be arranged carefully.

---

# 7. Nested if Statements

A nested if statement means placing one `if` statement inside another `if` statement.

It is useful when a second condition should be checked only after the first condition is satisfied.

### Syntax

```python
if condition1:

    if condition2:
        statement1

    else:
        statement2

else:
    statement3
```

### Example: Login Authentication

```python
username = input("Enter username: ")
password = input("Enter password: ")

if username == "Admin":

    if password == "python123":
        print("Login Successful")

    else:
        print("Incorrect Password")

else:
    print("Invalid Username")
```

**Output:**

```text
Enter username: Admin
Enter password: python123
Login Successful
```

### Explanation

- First, Python checks the username.
- If the username is correct, it checks the password.
- If both are correct, login is successful.
- If the username is incorrect, the password condition is never checked.

### Where is Nested if used?

- Login authentication.
- Banking applications.
- Payment verification.
- User access permissions.
- Multi-level eligibility checks.

---

# 8. Difference Between if, if-else, if-elif-else and Nested if

| Feature | if | if-else | if-elif-else | Nested if |
|---|---|---|---|---|
| Conditions | One | One | Multiple | Multiple levels |
| Alternative block | No | Yes | Yes | Optional |
| Execution | When True | One of two blocks | First matching block | Depends on outer condition |
| Usage | Simple checking | Two outcomes | Multiple choices | Dependent conditions |

---

# 9. Conditional Statements with Logical Operators

Logical operators can combine multiple conditions inside conditional statements.

Python supports:

- `and`-Both conditions must be True.
- `or`- At least one condition must be True.
- `not` -Reverses the Boolean result.

### Example 1: Scholarship Eligibility

```python
marks = 85
income = 250000

if marks >= 80 and income <= 300000:
    print("Eligible for scholarship")
else:
    print("Not eligible")
```

### Example 2: Free Delivery

```python
amount = 400
premium_member = True

if amount >= 500 or premium_member:
    print("Free delivery available")
else:
    print("Delivery charges applicable")
```

### Example 3: Account Block Check

```python
is_blocked = False

if not is_blocked:
    print("Account access allowed")
else:
    print("Account is blocked")
```

---

# 10. Conditional Statements with Comparison Operators

Comparison operators are frequently used inside conditions.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `a == b` |
| `!=` | Not equal to | `a != b` |
| `>` | Greater than | `a > b` |
| `<` | Less than | `a < b` |
| `>=` | Greater than or equal to | `a >= b` |
| `<=` | Less than or equal to | `a <= b` |

Example:

```python
number = 50

if number > 0:
    print("Positive number")
```

---

# 11. The pass Statement

The `pass` statement is used as a placeholder when a statement is syntactically required but you do not want to write any code yet.

### Example

```python
age = 20

if age >= 18:
    pass
```

The program does nothing inside this if block.

It is useful while developing a program when you plan to add the logic later.

---

# 12. Short-Hand Conditional Expression (Ternary Operator)

Python also supports writing a simple if-else expression in one line.

### Syntax

```python
value_if_true if condition else value_if_false
```

### Example

```python
age = 20

result = "Eligible" if age >= 18 else "Not Eligible"

print(result)
```

**Output:**

```text
Eligible
```

This is called a conditional expression or ternary conditional expression.

Use it for simple decisions. For complex logic, normal if-else statements are easier to understand.

---

# 13. Indentation in Python

Indentation means the spaces at the beginning of a line.

Python uses indentation to identify which statements belong to a particular block.

### Correct indentation

```python
age = 20

if age >= 18:
    print("Eligible")
```

### Incorrect indentation

```python
age = 20

if age >= 18:
print("Eligible")
```

The incorrect example produces an `IndentationError`.

**Remember:** Python generally uses four spaces for each indentation level. Be consistent.

---

# 14. Truthy and Falsy Values in Conditions

Python allows values other than True and False to be used in conditions.

### Falsy Values

The following values are treated as False:

- `False`
- `None`
- `0`
- `0.0`
- `""` (empty string)
- `[]` (empty list)
- `{}` (empty dictionary)
- `()` (empty tuple)
- `set()` (empty set)

### Truthy Values

Most other values are treated as True.

### Example

```python
name = input("Enter your name: ")

if name:
    print("Welcome", name)
else:
    print("Name cannot be empty")
```

If the user enters an empty string, the else block executes.

---

# 15. Common Mistakes in Conditional Statements

### Mistake 1: Using = instead of ==

Incorrect:

```python
if age = 18:
    print("Eligible")
```

Correct:

```python
if age == 18:
    print("Eligible")
```

`=` assigns a value, while `==` compares two values.

### Mistake 2: Forgetting the colon

Incorrect:

```python
if age >= 18
    print("Eligible")
```

Correct:

```python
if age >= 18:
    print("Eligible")
```

### Mistake 3: Incorrect indentation

Incorrect:

```python
if age >= 18:
print("Eligible")
```

Correct:

```python
if age >= 18:
    print("Eligible")
```

### Mistake 4: Incorrect condition order

Incorrect:

```python
marks = 95

if marks >= 40:
    print("Pass")

elif marks >= 90:
    print("Grade A")
```

The first condition is already True, so Grade A is never printed.

Correct:

```python
if marks >= 90:
    print("Grade A")

elif marks >= 40:
    print("Pass")

else:
    print("Fail")
```

### Mistake 5: Forgetting input type conversion

Incorrect:

```python
age = input("Enter age: ")

if age >= 18:
    print("Eligible")
```

Correct:

```python
age = int(input("Enter age: "))

if age >= 18:
    print("Eligible")
```

`input()` returns a string. Convert it to an integer when performing numeric comparisons.

---

# 16. Real-World Applications of Conditional Statements

Conditional statements are used in almost every software application.

| Application | Conditional Logic |
|---|---|
| Login System | Check username and password |
| Banking System | Check available balance |
| E-commerce | Apply discounts |
| Education System | Calculate grades |
| Food Ordering | Check item availability |
| Hospital System | Check appointment availability |
| Railway Booking | Check seat availability |
| Job Portal | Check candidate eligibility |
| Payment Gateway | Verify payment status |
| User Management | Check user permissions |

---

# 17. Interview Questions and Answers

**Q1. What are conditional statements in Python?**

Conditional statements are used to execute different blocks of code based on whether a condition is True or False.

**Q2. What is the difference between if and if-else?**

`if` executes a block only when its condition is True. `if-else` provides an alternative block when the condition is False.

**Q3. What is elif in Python?**

`elif` means else if. It allows us to check multiple conditions in a program.

**Q4. What is a nested if statement?**

A nested if statement is an if statement placed inside another if statement.

**Q5. Can we use multiple elif statements?**

Yes, Python allows multiple elif statements.

**Q6. Is else compulsory in Python?**

No, else is optional.

**Q7. What happens if multiple conditions are True in an if-elif-else chain?**

Only the first True condition's block executes. The remaining conditions are skipped.

**Q8. What is indentation in Python?**

Indentation refers to spaces at the beginning of a line. Python uses indentation to define code blocks.

**Q9. What is the ternary operator in Python?**

It is a one-line conditional expression used to select a value based on a condition.

**Q10. What is the purpose of pass?**

`pass` is a placeholder statement that does nothing when executed.

---

# 18. Practice Questions

After completing the theory, solve these questions using separate Python files.

### Beginner Level

1. Check whether a number is positive.
2. Check whether a number is even or odd.
3. Check whether a person is eligible to vote.
4. Check whether a number is divisible by 5.
5. Check whether a student has passed or failed.

### Intermediate Level

6. Create a student grading system.
7. Create a simple login validation system.
8. Check whether a number is positive, negative, or zero.
9. Create a discount calculator.
10. Create a basic ATM withdrawal validation program.

### Advanced Level

11. Create a calculator using if-elif-else.
12. Create a ticket pricing system based on age.
13. Create an employee bonus eligibility system.
14. Create a restaurant ordering system.
15. Create a multi-level login authentication system using nested if.

---

# 19. Learning Outcomes

After completing this chapter, you should be able to:

- Understand how decision-making works in Python.
- Use if, if-else, and if-elif-else.
- Implement nested conditional statements.
- Combine logical and comparison operators with conditions.
- Understand indentation and truthy/falsy values.
- Build real-world decision-making programs.
- Solve basic conditional programming interview questions.

**Next Step:** Implement each conditional statement through practical Python programs and mini-projects.