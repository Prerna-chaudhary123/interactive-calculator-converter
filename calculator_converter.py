
def get_number(prompt):
    """Get a valid number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


def calculator():
    print("\n--- Basic Calculator ---")
    num1 = get_number("Enter first number: ")
    operator = input("Enter operator (+, -, *, /): ")
    num2 = get_number("Enter second number: ")

    if operator == "+":
        print("Result:", num1 + num2)
    elif operator == "-":
        print("Result:", num1 - num2)
    elif operator == "*":
        print("Result:", num1 * num2)
    elif operator == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            print("Result:", num1 / num2)
    else:
        print("Invalid operator!")


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Choose conversion (1 or 2): ")

    if choice == "1":
        km = get_number("Enter distance in kilometers: ")
        miles = km * 0.621371
        print("Distance in miles:", round(miles, 2))

    elif choice == "2":
        celsius = get_number("Enter temperature in Celsius: ")
        fahrenheit = (celsius * 9/5) + 32
        print("Temperature in Fahrenheit:", round(fahrenheit, 2))

    else:
        print("Invalid conversion choice!")


def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR & UNIT CONVERTER =====")
        print("1. Calculator")
        print("2. Unit Converter")
        print("3. Quit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            calculator()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            print("Thank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
