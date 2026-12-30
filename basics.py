
# 1. Variables and Data Types

student_name = "Kavya"
student_age = 20
percentage = 89.5
is_learning = True

print("Student Name:", student_name)
print("Age:", student_age)
print("Percentage:", percentage)
print("Learning Python:", is_learning)

print(type(student_name))
print(type(student_age))
print(type(percentage))
print(type(is_learning))


# 2. Input and Output

name = input("\nWhat is your name? ")
print(f"Hello {name}, welcome to Python!")


# 3. Type Conversion

first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))

print("Total:", first_num + second_num)


# 4. Operators

x = 15
y = 4

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Remainder:", x % y)
print("Exponent:", x ** y)


# 5. If, Elif and Else

score = int(input("\nEnter your score: "))

if score >= 90:
    print("Excellent!")
elif score >= 70:
    print("Very Good!")
elif score >= 50:
    print("Good!")
else:
    print("Keep Practicing!")


# 6. For Loop

for number in range(1, 6):
    print("Number:", number)


# 7. While Loop

value = 1

while value <= 5:
    print("Value:", value)
    value += 1


# 8. Break and Continue

for number in range(1, 8):
    if number == 2:
        continue
    if number == 6:
        break
    print("Current:", number)


# 9. Lists

colors = ["red", "blue", "green"]

print(colors[0])
print(colors[1:])

colors.append("yellow")
colors.remove("blue")
colors.sort()

print("Final Colors:", colors)


# 10. String Methods

text = "  Learning Python Programming  "

print(text.lower())
print(text.upper())
print(text.strip())
print(text.split())
print(text.replace("Python", "Java"))
print("Python" in text)
