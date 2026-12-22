#Password Generator !

import numpy.random as rd
import string

print("Welcome to the PyPassword Generator!")
letters = int(input("How many letters would you like in your password ?"))
symbols = int(input("How many symbols would you like in your password ?"))
numbers = int(input("How many numbers would you like in your password ?"))

data_letters = list(string.ascii_letters)
data_symbols = ["#", "?", "!", "@", "$", "%", "^", "&", "*", "-", "'", "+", "(", ")", "_", "[", "]"]
data_numbers = list(string.digits)
password = []

for i in range(letters):
    password.append(data_letters[rd.randint(0,len(data_letters))])
for i in range(symbols):
    password.append(data_symbols[rd.randint(0,len(data_symbols))])
for i in range(numbers):
    password.append(data_symbols[rd.randint(0,len(data_numbers))])

rd.shuffle(password)
print(f"Here is your password: {"".join(password)}")

if len(password) <=12:
    print("Your password is weak, try to include atleast 12 characters for a stronger password!")
elif len(password) == 12:
    print("Your password is medium, try to include atleast 12 characters for a stronger password!")
else: 
    print("Your password is strong!")
