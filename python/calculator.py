
def add_numbers(a, b, operator):

    if operator == 'add':
        return a + b

    elif operator == 'subtract':
        return a - b

    elif operator == 'multiply':
        return a * b

    elif operator == 'divide':
        try:
            return a / b
        except ZeroDivisionError:
            return "Cannot divide by zero"

    else:
        return "Invalid operation"


while True:

    print("\nEnter 'exit' to stop the calculator")

    user = input("Do you want to continue? (yes/exit): ")

    if user.lower() == "exit":
        print("Calculator stopped!")
        break

    try:
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        operator = input(
            "Enter the operation (add, subtract, multiply, divide): "
        )

        result = add_numbers(a, b, operator)

        print("Result:", result)

    except ValueError:
        print("Please enter a valid number!")
