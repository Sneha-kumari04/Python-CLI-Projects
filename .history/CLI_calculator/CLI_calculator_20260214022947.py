
def calc_sum(num1, num2):
    return num1 + num2

def calc_sub(num1, num2):
    return num1 - num2

def calc_mul(num1, num2):
    return num1 * num2

def calc_div(num1, num2):
    if num2 == 0:
        return "Error: Division by zero is not allowed."
    return num1 / num2

def calc_remainder(num1, num2):
    if num2 == 0:
        return "Error: Division by zero is not allowed."
    return num1 % num2

while True:

   print("\n====== A CLI based Calculator ====")
   print(" \nChoose operations:")
   print(" 1. Addition")
   print(" 2. Subtraction")
   print(" 3. Multiplication")
   print(" 4. Division")
   print(" 5. Remainder")
   print(" 0. Exit")

   choice = int(input("Enter your choice = "))
   if choice == 0:
       print("Invalid ouput. Please enter correct choice number:")


       num1 = float(input("Enter first number = "))
       num2 = float(input("Enter second number = "))

       if choice == 1:
         sum = calc_sum(num1, num2)
         print(sum)
        elif choice == 2:
           sub = calc_sub(num1, num2)
          print(sub)
         elif choice ==3: 
            mul = calc_mul(num1, num2)
             print(mul)
        elif choice ==4: 
              div = calc_div(num1, num2)
       print(div)
       elif choice ==5: 
        rem = calc_remainder(num1, num2)
        print(rem)
        else:
        print("Invalid choice")

