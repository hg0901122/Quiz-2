def add(a, b):
    return(a + b)
def subtract(a, b):
    return(a - b)
def divide(a, b):
    return(a / b)
def multiply(a, b):
    return(a * b)

print("""Calculator options:
1 - addition
2 - subtraction
3 - division
4 - multiplycation""")
try:
    calctype = int(input("Enter a number from the menu: "))

    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))

    print(f"""Type: {calctype}
    First number: {num1}
    Second number: {num2}""")

    if calctype == 1:
        result = add(num1, num2)
        print(f"The result of the calculation is: {result}")
    elif calctype == 2:
        result = subtract(num1, num2)
        print(f"The result of the calculation is: {result}")
    elif calctype == 3:
        result = divide(num1, num2)
        print(f"The result of the calculation is: {result}")
    elif calctype == 4:
        result = multiply(num1, num2)
        print(f"The result of the calculation is: {result}")
    else:
        print(f"You input '{calctype}' is invalid - please try again.")
except ValueError:
    print("ValueError: You input must be an intiger.")
except ZeroDivisionError:
    print("ZeroDivisionError: You can't divide by 0.")