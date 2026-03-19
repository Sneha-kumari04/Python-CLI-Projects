"""
A command-line based Password generator built using Python that creates a secure password by combining 
user-defined criteia such as character's lowercase, uppercase ,digits, and symbols. 
"""
import random
import string
print("\n" + "="*50)
print(" ")
print("       CLI based Python Password Generator ")
print("\n" + "="*50)

print("\n" + "-"*50)
print(" ")
length = int(input("Enter your password length:-- "))
print("\n" + "-"*50)
print(" ")

if length <= 0:
   print(" ---------Invalid length")

   print("          Hint: Enter the positive integer for the generating password! ---------")
   print(" ")
   exit()

print(" ")
use_lowercase = input("1.your password contains Lowercase ? (y or n): ")
use_uppercase = input("2.your password contains Uppercase ? (y or n): ")
use_digits = input("3.your password contains digits ? (y or n): ")
use_symbols = input("4.your password contains symbols? (y or n): ")

print("\n" + "-"*50)

char_set = ""

if use_lowercase.lower() == "y":
   char_set += string.ascii_lowercase


if use_uppercase.lower() == "y":
   char_set += string.ascii_uppercase

if use_digits.lower() == "y":
   char_set += string.digits

if use_symbols.lower() == "y":
   char_set += string.punctuation

if char_set == "" :
   print(" ")
   print("        Error: NO SELECTIONS     ")
   print("\n" + "-"*50)
else:
   password = ""
   for i in range(length):
      password += random.choice(char_set)

print(" ")
print(f"     Your password is: {password}")
print("     Thanks for showing your intrest..")
print("\n" + "-"*50)
print(" ")


