"""
CLI Calculator
Built to practice control flow, functions,
and structured problem-solving.
"""

# define sum
def calc_sum(a, b):
    return a + b

#  define subtraction
def calc_sub(a, b):
    return a - b

# define multiplication
def calc_mul(a, b):
    return a * b

# define division
def calc_div(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

# define remainder
def calc_remainder(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a % b


while True:
    print("\n===== A CLI  based Calculator =====")
    print("-----------------------------")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Remainder")
    print("0. Exit")
    print("----------------------------")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if choice == 0:
        print("Exiting calculator. Thanks for using!")
        break

    try:
            print("-----------------------------------")
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            print("-----------------------------------")
    except ValueError:
            print("Invalid number input.")
            continue

    if choice == 1:
        result = calc_sum(num1, num2)
    elif choice == 2:
        result = calc_sub(num1, num2)
    elif choice == 3:
        result = calc_mul(num1, num2)
    elif choice == 4:
        result = calc_div(num1, num2)
    elif choice == 5:
        result = calc_remainder(num1, num2)

    print("Result:", result)
    print("-----------------------------------")
else:
    print("Invalid choice. Try again")

print("---------------THANKS---------------")


