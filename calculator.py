
import math

def calculator():
    print("=== Smart Calculator ===")
    print("Choose an option:")
    print("1) Basic Operations (+, -, *, /)")
    print("2) Power & Square Root")
    print("3) Unit Conversions")
    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Operation (+, -, *, /): ")
        if op == "+":
            print("Result:", a + b)
        elif op == "-":
            print("Result:", a - b)
        elif op == "*":
            print("Result:", a * b)
        elif op == "/":
            if b != 0:
                print("Result:", a / b)
            else:
                print("Error: Division by zero")
        else:
            print("Invalid operation!")

    elif choice == "2":
        num = float(input("Enter number: "))
        action = input("Power (p) or Square Root (s): ").lower()
        if action == "p":
            exp = float(input("Enter exponent: "))
            print("Result:", math.pow(num, exp))
        elif action == "s":
            print("Result:", math.sqrt(num))
        else:
            print("Invalid choice!")

    elif choice == "3":
        print("Conversions: ")
        print("1) Celsius → Fahrenheit")
        print("2) Fahrenheit → Celsius")
        print("3) Kilometers → Miles")
        print("4) Miles → Kilometers")
        conv = input("Enter choice (1/2/3/4): ")

        if conv == "1":
            c = float(input("Enter °C: "))
            print("Result:", (c * 9/5) + 32, "°F")
        elif conv == "2":
            f = float(input("Enter °F: "))
            print("Result:", (f - 32) * 5/9, "°C")
        elif conv == "3":
            km = float(input("Enter km: "))
            print("Result:", km * 0.621371, "miles")
        elif conv == "4":
            miles = float(input("Enter miles: "))
            print("Result:", miles / 0.621371, "km")
        else:
            print("Invalid conversion!")

    else:
        print("Invalid option!")

if __name__ == "__main__":
    calculator()
