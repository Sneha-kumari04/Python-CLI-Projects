"""
CLI ATM Simulator
Built to practice structured programming,
control flow, and clean function design.
"""
balance = 1000 # Initial balance

# deposite money function 
def calc_sum(balance, amount):
    balance += amount
    return balance

# withdraw money function 
def calc_sub(balance, amount):
    balance -= amount
    return balance 

# Check balance definition
def check_balance(balance):
   print("\nYour current balance is =", balance)


print("\n" + "="*35)
print(" ")
print("      Welcome to Python CLI ATM  ")
print("\n" + "="*35)

while True:
   print("\n" + "-"*35)
   print(" ")
   print("1. Check Balance")
   print("2. Deposite ")
   print("3. Withdraw")
   print("0. Exit")
   print("\n" + "-"*35)
   print(" ")

   choice = int(input("Select your choice - "))

   print("\n" + "-"*35)

   if choice == 1:
      check_balance(balance)
 
   elif choice == 2:
    amount = float(input("Enter your amount :"))
    if amount > 0:
      balance = calc_sum(balance,amount)
      print("✔ Deposit Successful!")
      print("\n" + "-"*35)
      print(" ")
      print("Your total balance is = ", balance)
    else:
       print("Enter a valid amount")

   elif choice == 3:
      amount = float(input("Enter your  withdraw amount : "))
      print(" ")
      if amount > 0 and  amount <= balance: 
        balance = calc_sub(balance, amount)
        
        print("    Withdrawal Sucessful ! ")
        print("\n" + "-"*35)
        print(" ")
        print("Your remain balance is = ", balance)
      else:
        print("✖ Insufficient Balance.")

   elif choice == 0:
    print(" ")
    print("     Exiting the python ATM...       ")
    break 

else:
   print("Invalid choice")


print("                       ~ THANKS FOR VISTING ")


