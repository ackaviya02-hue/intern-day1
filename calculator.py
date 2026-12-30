
import math

print("=" * 40)
print("       ADVANCED PYTHON CALCULATOR")
print("=" * 40)

history = []

while True:

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Floor Division (//)")
    print("8. Square Root (√)")
    print("9. Percentage")
    print("10. View History")
    print("11. Clear History")
    print("12. Exit")

    choice = input("\nEnter your choice (1-12): ")

    if choice == "12":
        print("\nThank you for using the calculator!")
        break

    elif choice == "10":
        print("\n===== CALCULATION HISTORY =====")

        if history:
            for item in history:
                print(item)
        else:
            print("No calculations yet.")

        continue

    elif choice == "11":
        history.clear()
        print("History cleared!")
        continue

    elif choice == "8":
        try:
            num = float(input("Enter a number: "))

            if num < 0:
                print("Cannot calculate square root of a negative number!")
            else:
                result = math.sqrt(num)
                calculation = f"√{num} = {result}"
                print("Result:", result)
                history.append(calculation)

        except ValueError:
            print("Please enter a valid number!")

        continue

    elif choice == "9":
        try:
            num = float(input("Enter the number: "))
            percent = float(input("Enter percentage: "))

            result = (num * percent) / 100

            calculation = f"{percent}% of {num} = {result}"
            print("Result:", result)
            history.append(calculation)

        except ValueError:
            print("Please enter valid numbers!")

        continue

    if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid choice! Please select 1-12.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = num1 + num2
            symbol = "+"

        elif choice == "2":
            result = num1 - num2
            symbol = "-"

        elif choice == "3":
            result = num1 * num2
            symbol = "*"

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero!")
                continue
            result = num1 / num2
            symbol = "/"

        elif choice == "5":
            if num2 == 0:
                print("Cannot calculate modulus with zero!")
                continue
            result = num1 % num2
            symbol = "%"

        elif choice == "6":
            result = num1 ** num2
            symbol = "**"

        elif choice == "7":
            if num2 == 0:
                print("Cannot divide by zero!")
                continue
            result = num1 // num2
            symbol = "//"

        calculation = f"{num1} {symbol} {num2} = {result}"

        print("\nResult:", result)
        history.append(calculation)

    except ValueError:
        print("Invalid input! Please enter numbers only.")

    except OverflowError:
        print("The result is too large!")

    print("\n" + "-" * 40)
