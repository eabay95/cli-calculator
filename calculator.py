def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def display_history(history):
    if not history:
        print("No calculations yet.")
        return
    print("\nCalculation History:")
    for i, (input1, input2, operation, result) in enumerate(history, start=1):
        print(f"{i}: {input1} {operation} {input2} = {result}")
    print()

def main():
    # Your implementation here
    print("Welcome to the calculator!")
    history = []
    while True:
        try:
            input1 = float(input("Enter the first number: "))
            input2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
            continue
        
        operation = input("Enter the operation (+, -, *, /): ")
        
        if operation == "+":
            result = add(input1, input2)
        elif operation == "-":
            result = subtract(input1, input2)
        elif operation == "*":
            result = multiply(input1, input2)
        elif operation == "/":
            try:
                result = divide(input1, input2)
            except ValueError as e:
                print(e)
                continue
        else:
            print("Invalid operation")
            continue
        
        print(f"Result: {result}")
        history.append((input1, input2, operation, result))
        repeat = input("Another calculation? (y/n): ")
        if repeat.strip().lower() != "y":
            display_history(history)
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()