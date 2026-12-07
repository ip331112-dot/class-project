"""A simple calculator for the four basic arithmetic operations."""


def calculator(num1, num2):
    """Ask for an operator and return the calculation result."""
    operator = input("Enter an operator (+, -, *, /): ").strip()

    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "Error: cannot divide by zero."
        return num1 / num2
    else:
        return "Error: invalid operator. Please choose +, -, *, or /."


def main():
    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Error: please enter valid numbers.")
        return

    result = calculator(first_number, second_number)
    print("The result is:", result)


if __name__ == "__main__":
    main()
