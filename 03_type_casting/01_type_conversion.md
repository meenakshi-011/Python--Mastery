# 05. Type Casting in Python

## 1. Introduction to Type Casting

Type casting is the process of converting a value from one data type into another data type.

Python provides built-in functions that allow programmers to convert values between different data types.

For example:
- Integer to Float
- Float to Integer
- Integer to String
- String to Integer

Type casting is useful when working with user input, performing calculations, handling data, and processing information.

## 2. Types of Type Conversion

Python supports two main types of type conversion:

### A. Implicit Type Conversion

Implicit Type Conversion is the process in which Python automatically converts one data type into another without requiring the programmer to perform the conversion manually.

**Example:**

```python
a = 10
b = 5.5

result = a + b

print(result)
print(type(result))
```

**Output:**

```text
15.5
<class 'float'>
```

**Explanation:**

- Variable `a` contains an integer.
- Variable `b` contains a float.
- Python automatically converts the integer into a float during the calculation.
- The result is a float.

### B. Explicit Type Conversion

Explicit Type Conversion is the process in which a programmer manually converts a value from one data type into another using built-in conversion functions.

It is also known as Type Casting.

**Example:**

```python
age = "20"

age = int(age)

print(age)
print(type(age))
```

**Output:**

```text
20
<class 'int'>
```

**Explanation:**

- Initially, `age` contains a string value.
- The `int()` function converts the string into an integer.
- The variable now stores an integer value.

## 3. Common Type Casting Functions

Python provides several built-in functions for type conversion.

| Function | Description | Example |
|---|---|---|
| `int()` | Converts a compatible value into an integer | `int("10")` |
| `float()` | Converts a compatible value into a float | `float("10.5")` |
| `str()` | Converts a value into a string | `str(100)` |
| `bool()` | Converts a value into a Boolean | `bool(1)` |
| `list()` | Converts an iterable into a list | `list((1, 2))` |
| `tuple()` | Converts an iterable into a tuple | `tuple([1, 2])` |
| `set()` | Converts an iterable into a set | `set([1, 2, 2])` |

## 4. Examples of Type Casting

### Integer to Float

```python
number = 10
result = float(number)

print(result)
print(type(result))
```

Output:

```text
10.0
<class 'float'>
```

### Float to Integer

```python
number = 15.75
result = int(number)

print(result)
print(type(result))
```

Output:

```text
15
<class 'int'>
```

Note: Converting a float to an integer removes the decimal part. It does not round the number.

### Integer to String

```python
number = 100
result = str(number)

print(result)
print(type(result))
```

Output:

```text
100
<class 'str'>
```

### String to Integer

```python
number = "250"
result = int(number)

print(result)
print(type(result))
```

Output:

```text
250
<class 'int'>
```

### String to Float

```python
number = "25.5"
result = float(number)

print(result)
print(type(result))
```

Output:

```text
25.5
<class 'float'>
```

## 5. Important Points to Remember

1. Python supports both implicit and explicit type conversion.
2. Implicit conversion is performed automatically by Python.
3. Explicit conversion is performed manually by the programmer.
4. The `int()` function removes the decimal part when converting a float.
5. A string must contain a valid numeric representation to be converted into an integer or float.
6. Invalid conversions can raise a `ValueError`.

## 6. Type Casting Errors

Not every value can be converted into every data type.

**Example:**

```python
number = "Hello"
result = int(number)
```

Output:

```text
ValueError: invalid literal for int()
```

**Explanation:**

The string `"Hello"` does not represent a valid integer, so Python raises a `ValueError`.

## 7. Conclusion

Type Casting is an important concept in Python that allows programmers to convert data from one type to another.

It helps in performing calculations, processing user input, and managing different types of data efficiently.