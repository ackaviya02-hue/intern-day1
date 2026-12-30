
from datetime import datetime

name = input("Enter your name: ")
age = int(input("Enter your age: "))

hour = datetime.now().hour

if hour < 12:
    print("Good Morning!")
elif hour < 17:
    print("Good Afternoon!")
else:
    print("Good Evening!")

print(f"Welcome, {name}!")
print(f"You are {age} years old.")

mood = input("How are you today? ").lower()

if mood == "happy":
    print("Keep smiling! Have a wonderful day!")
elif mood == "sad":
    print("Don't worry! Stay strong!")
else:
    print("Have an amazing day!")

print("Thank you for visiting!")
