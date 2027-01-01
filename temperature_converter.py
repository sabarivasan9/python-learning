def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def main():
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose an option: ")
    value = float(input("Temperature: "))
    if choice == "1":
        print(f"{value} C = {celsius_to_fahrenheit(value):.2f} F")
    elif choice == "2":
        print(f"{value} F = {fahrenheit_to_celsius(value):.2f} C")
    else:
        print("Please choose 1 or 2.")


if __name__ == "__main__":
    main()
