# ================================
# Python Operators Assignment
# Author: Kummari Giribabu
# ================================

# 1. Arithmetic Operators

length = float(input("Enter length: "))
width = float(input("Enter width: "))

area = length * width
perimeter = 2 * (length + width)

print("\nArithmetic Operators")
print("Area =", area)
print("Perimeter =", perimeter)
print("Addition =", length + width)
print("Subtraction =", length - width)
print("Multiplication =", length * width)
print("Division =", length / width)
print("Modulus =", length % width)
print("Power =", length ** 2)

# ----------------------------

# 2. Comparison Operators

def compare_numbers(a, b):

    print("\nComparison Operators")

    if a > b:
        print(a, "is greater than", b)

    if a < b:
        print(a, "is less than", b)

    if a == b:
        print("Both numbers are equal")

    if a != b:
        print("Numbers are not equal")

    if a >= b:
        print(a, "is greater than or equal to", b)

    if a <= b:
        print(a, "is less than or equal to", b)

num1 = int(input("\nEnter first number: "))
num2 = int(input("Enter second number: "))

compare_numbers(num1, num2)

# ----------------------------

# 3. Logical Operators

num = int(input("\nEnter a number: "))

print("\nLogical Operators")

if num >= 10 and num <= 50:
    print("Number is between 10 and 50")

if num < 10 or num > 50:
    print("Number is outside the range")

if not(num == 0):
    print("Number is not zero")

text = input("Enter a word: ")

if text == "Python":
    print("Pattern matched")
else:
    print("Pattern not matched")

# ----------------------------

# 4. Assignment Operators

print("\nAssignment Operators")

x = 10
print("Initial Value:", x)

x += 5
print("After += :", x)

x -= 3
print("After -= :", x)

x *= 2
print("After *= :", x)

x /= 4
print("After /= :", x)

x %= 3
print("After %= :", x)

x **= 2
print("After **= :", x)

# ----------------------------

# 5. Identity & Membership Operators

print("\nIdentity Operators")

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print("a is b :", a is b)
print("a is c :", a is c)
print("a is not c :", a is not c)

print("\nMembership Operators")

numbers = [10, 20, 30, 40]

print("20 in numbers :", 20 in numbers)
print("50 in numbers :", 50 in numbers)
print("50 not in numbers :", 50 not in numbers)

language = "Python Programming"

print("'Python' in language :", "Python" in language)
print("'Java' not in language :", "Java" not in language)
