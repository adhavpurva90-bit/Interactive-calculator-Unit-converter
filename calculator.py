
# Interactive Calculator & Unit Converter

while True:
    print("\n===== MAIN MENU =====")
    print("1. Arithmetic Calculator")
    print("2. Currency Converter")
    print("3. Unit Converter")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Arithmetic Calculator
    if choice == "1":
        print("\n--- Arithmetic Calculator ---")
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        op = input("Choose operation: ")

        if op == "1":
            print("Result:", a + b)
        elif op == "2":
            print("Result:", a - b)
        elif op == "3":
            print("Result:", a * b)
        elif op == "4":
            if b != 0:
                print("Result:", a / b)
            else:
                print("Cannot divide by zero!")
        else:
            print("Invalid operation!")

    # Currency Converter
    elif choice == "2":
        print("\n--- Currency Converter ---")
        print("1. INR to USD")
        print("2. USD to INR")

        currency = input("Choose conversion: ")
        amount = float(input("Enter amount: "))

        if currency == "1":
            result = amount / 85
            print("USD:", round(result, 2))
        elif currency == "2":
            result = amount * 85
            print("INR:", round(result, 2))
        else:
            print("Invalid choice!")

    # Unit Converter
    elif choice == "3":
        print("\n--- Unit Converter ---")
        print("1. Kilometres to Metres")
        print("2. Metres to Kilometres")
        print("3. Celsius to Fahrenheit")
        print("4. Kilograms to Grams")

        unit = input("Choose conversion: ")
        value = float(input("Enter value: "))

        if unit == "1":
            print("Metres:", value * 1000)
        elif unit == "2":
            print("Kilometres:", value / 1000)
        elif unit == "3":
            print("Fahrenheit:", (value * 9/5) + 32)
        elif unit == "4":
            print("Grams:", value * 1000)
        else:
            print("Invalid choice!")

    # Exit
    elif choice == "4":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
