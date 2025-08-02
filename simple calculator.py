def calculator():
    print("======= Simple Python Calculator =======")

    while True:
        try:
            num1 = float(input("Enter the first number: "))
            operator = input("Enter operation (+, -, *, /, %, //, **): ")
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input! Please enter numeric values.")
            continue

        # Perform calculation
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                continue
            result = num1 / num2
        elif operator == '%':
            if num2 == 0:
                print("Error: Modulus by zero is not allowed.")
                continue
            result = num1 % num2
        elif operator == '//':
            if num2 == 0:
                print("Error: Floor division by zero is not allowed.")
                continue
            result = num1 // num2
        elif operator == '**':
            result = num1 ** num2
        else:
            print("Invalid operator! Please use +, -, *, /, %, //, or **.")
            continue

        print(f"Result: {num1} {operator} {num2} = {result}")

        again = input("\nDo you want to calculate again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for using the calculator!")
            break


# Run the calculator
calculator()
