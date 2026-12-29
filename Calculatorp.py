def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("This is not a valid number. please try again.")

def perform_operation(x, operator,y):
    if operator == "+":
        return x + y
    elif operator == "-":
        return x - y
    elif operator == "*":
        return x * y
    elif operator == "/":
        if y == 0:
            print("cannot divide by zero")
            return None
        return x / y
    else:
        print("Inalid oprator")
        return None

def calculator():
    print("___________________________________________\n ")
    print("        wlecome to the calculator!\n ")
    x = get_number("Enter the first number: ")

    while True:
        operator = input("Enter a mathematical operator (+,-,*,/): ")
        y = get_number("Enter the next number: ")

        result = perform_operation(x,operator,y)
        if result != None:
            print(f"{x} {operator} {y} \nresult: {result}")
            x = result

        another_operation = input("Do you want to do anoter operation (Y/N): ").strip().upper()
        if another_operation != "Y":
            break

    print(" \n       The calculator has been closed.")