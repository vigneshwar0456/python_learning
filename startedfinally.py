a = "hello how are you"
print(a [5:9:1])
print(a[13:17:1])
print(a[0:5:1])





name = "vigneshwar"
age = 19

print("hi my name is", name, "and my age is", age)

age = int(input("what is your age :- "))

print(f"hello your age is {age+24}")

# Arithmetic Operators
# numbers - int, float, complex
# (+, -, /, //, *, **, %)

a = 10
b = 20
c = 12
d = 56
print(a + b + c + d + 23 + 56)

a = 34
print(a - 12)

a = 15
print(a // 2)

print(12 * 12)

print(10000 ** 1000)  # prints a very long number

print(37 % 5)

"""
() — Brackets
** — Exponent (right to left: 2**2**3 = 2**(2**3))
* / // % — Multiplication, Division, Floor Division, Modulus
+ - — Addition, Subtraction
"""
print(10 / 2 * 5)
print(10 * 2 / 5)

print(3 + 4 * 2)
print(15 // 4 + 15 % 4)
print(3 + 2 ** 2 * 5 - 1)

# Comparison operators
# (==, >, <, >=, <=, !=)

print(16 == 16)
print(12 > 14)
print(12 < 45)
print(12 >= 12)
print(45 <= 56)

print(23 != 23)
print(23 != 56)

# and, or, not
print(12 > 10 and 34 == 34 and 45 == 45 and 10 > 20)
print(34 == 45 or 12 == 23 or 67 == 69 or 12 == 12)
print(not 12 == 34)

print((5 > 3 and 10 == 10) or (4 != 4 and 2 < 1))
print((10 == 10 and 23 != 23) or (34 == 12 and bool("hello")))
print(not (5 == 5 and 3 != 4) or (10 > 20))

# Assignment operator
a = 10

a += 10
a += 10
a += 10

print(a)