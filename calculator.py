CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "c_to_f_scale": 9 / 5,
    "c_to_f_offset": 32,
}

def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number like 10 or 3.5.")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b

def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]

def celsius_to_fahrenheit(c):
    return c * CONVERSION_FACTORS["c_to_f_scale"] + CONVERSION_FACTORS["c_to_f_offset"]

def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]

def convert_units():
    while True:
        print("\n1) km to miles  2) Celsius to Fahrenheit  3) kg to pounds")
        unit_choice = input("Choose conversion (1-3): ").strip()
        if unit_choice == "1":
            km = read_number("Enter kilometers: ")
            print("Result:", km_to_miles(km), "miles")
            break
        elif unit_choice == "2":
            c = read_number("Enter Celsius: ")
            print("Result:", celsius_to_fahrenheit(c), "F")
            break
        elif unit_choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Result:", kg_to_pounds(kg), "pounds")
            break
        else:
            print("Please choose 1, 2, or 3.")

def main():
    while True:
        print("\n1) Add  2) Subtract  3) Multiply  4) Divide  5) Convert units  6) Quit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        elif choice in ("1", "2", "3", "4"):
            num1 = read_number("First number: ")
            num2 = read_number("Second number: ")
            if choice == "1":
                print("Result:", add(num1, num2))
            elif choice == "2":
                print("Result:", subtract(num1, num2))
            elif choice == "3":
                print("Result:", multiply(num1, num2))
            else:
                print("Result:", divide(num1, num2))
        elif choice == "5":
            convert_units()
        else:
            print("Please pick a number from 1 to 6.")

if __name__ == "__main__":
    main()
