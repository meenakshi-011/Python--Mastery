# 03. Data Types in Python

## What is a Data Type?

A data type defines the kind of value a variable holds.

It tells Python what type of data is being stored
and how that data can be used.

## Why are Data Types Important?

1. They identify the type of value.
2. They help Python perform appropriate operations.
3. They help organize and manage different kinds of data.

## Built-in Data Types in Python

1. Numeric: int, float, complex
2. Boolean: bool
3. Text: str
4. Sequence: list, tuple, range
5. Mapping: dict
6. Set: set, frozenset
7. Binary: bytes, bytearray, memoryview
8. None: NoneType

## Checking Data Types

Python provides the built-in type() function
to identify the data type of a value.

Example:

age = 20
print(type(age))

Output:
<class 'int'>

## Dynamic Typing

Python automatically determines the data type
when a value is assigned to a variable.

## Your first Data Types challenge

#Practice checklist

# 1. create varriable that store your Name
# 2. create varriable that store your age 
# 3. create varriable that store your height 
# 4. create varriable that store wheather you are student or not 
# 5. print the data type of all four varriables using type().


# 04. Numeric Data Types in Python

Python has three built-in numeric data types:

1. Integer (`int`)
2. Float (`float`)
3. Complex (`complex`)

## 1. Integer (`int`)

An integer is a whole number without a decimal point.

### Examples

```python
age = 20
marks = 95
temperature = -5
population = 100000
```

### Important Points

- Integers can be positive, negative or zero.
- They do not contain decimal points.
- Python integers can store very large whole numbers, limited by available memory.

### Example Program

```python
age = 20
marks = 95

print(age)
print(marks)

print(type(age))
```

Output:

```text
20
95
<class 'int'>
```

## 2. Float (`float`)

A float represents a number with a decimal point.

### Examples

```python
height = 5.5
price = 99.99
percentage = 85.75
temperature = -2.5
```

### Important Points

- Floats represent decimal or fractional values.
- They can be positive or negative.
- Python floats generally use 64-bit double-precision representation.
- Some decimal calculations may produce small precision errors.

### Example Program

```python
height = 5.5
price = 99.99

print(height)
print(price)

print(type(height))
```

Output:

```text
5.5
99.99
<class 'float'>
```

### What is Double?

In many programming languages, floating-point numbers commonly have two types:

- Float: Usually 32-bit single precision.
- Double: Usually 64-bit double precision.

| Feature | Float | Double |
|---|---|---|
| Typical memory | 4 bytes | 8 bytes |
| Precision | About 6–7 decimal digits | About 15–16 decimal digits |
| Representation | Single precision | Double precision |

**Double in Python:**

- Python does not have a separate built-in double data type.
- Python's built-in `float` generally uses 64-bit double-precision representation.
- Therefore, even double-precision numbers are represented using the `float` type in Python.

Example:

```python
number = 99.999999999999

print(number)
print(type(number))
```

Output:

```text
99.999999999999
<class 'float'>
```

**Note:** This behaviour is specific to Python's built-in numeric types. Other programming languages may provide separate `float` and `double` types.

## 3. Complex (`complex`)

A complex number contains two parts:

1. Real part
2. Imaginary part

Mathematical representation:

a + bj

In Python, the letter `j` represents the imaginary part.

### Example

```python
number = 3 + 5j

print(number)
print(type(number))
```

Output:

```text
(3+5j)
<class 'complex'>
```

### Accessing Real and Imaginary Parts

Python provides `.real` and `.imag` attributes.

```python
number = 3 + 5j

print(number.real)
print(number.imag)
```

Output:

```text
3.0
5.0
```

## 4. Difference Between Numeric Data Types

| Feature | int | float | complex |
|---|---|---|---|
| Meaning | Whole number | Floating-point number | Real + imaginary |
| Example | 20 | 20.5 | 2+3j |
| Decimal values | No | Yes | Possible |
| Imaginary part | No | No | Yes |

## 5. Checking Numeric Data Types

Python provides the built-in `type()` function to identify the data type of a value.

Example:

```python
age = 20
height = 5.5
number = 3 + 5j

print(type(age))
print(type(height))
print(type(number))
```

Output:

```text
<class 'int'>
<class 'float'>
<class 'complex'>
```

## 6. Practice Questions

1. Create an integer variable storing your birth year.
2. Create a float variable storing a product price.
3. Create a complex number with real part 7 and imaginary part 4.
4. Print the data type of all three variables.
5. Add two integer numbers and print the result.
6. Create two float values and calculate their sum.
7. Access the real and imaginary parts of a complex number.

## Summary

- `int` stores whole numbers.
- `float` stores floating-point numbers.
- Python's `float` generally uses 64-bit double precision.
- Python does not have a separate built-in `double` type.
- `complex` stores real and imaginary parts.
- `type()` identifies the data type of a value.