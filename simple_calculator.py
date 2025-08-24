def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def divide(x, y):
    if y == 0:
        return
    return x / y

def multiply(x, y):
    return x * y

def print_menu():
    print("Select operation")
    print("1. Add")
    print("2. Subtract")
    print("3. Divide")
    print("4. Multiply")

def menu():
    while True:
        print_menu()
        choice = input("Enter choice (1/2/3/4/5): ")
        if choice == "5":
            print("Goodbye")
            break
        if choice in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Enter first number:"))
                num2 = float(input("Enter second number:"))
            except ValueError:
                print("Invalid input. Please enter a numeric value:\n")
                continue
            if choice == '1':
                result = add(num1, num2)
                op_symbol = '+'
            elif choice == '2':
                result = subtract(num1, num2)
                op_symbol = '-'
            elif choice == '3':
                result = divide(num1, num2)
                op_symbol = '÷'
            elif choice == '4':
                result = multiply(num1, num2)
                op_symbol = '*'

            print(f"{num1} {op_symbol} {num2} = {result}\n")
        else:
            print("Invalid choice. Please a select a number from 1 to 5.\n")

if __name__ == "__main__":
    menu()