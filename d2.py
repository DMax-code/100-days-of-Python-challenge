#Tip calculator ! 
print("Welcome to the tip calculator!")
print("What is the total bill amount?")
bill = float(input("$:"))
print("How much tip would you like to give?")
tip = int(input("Percent:"))
print("How many people to split the bill?")
people = int(input("People:"))
total = (bill + (bill*tip/100))/people
print(f"Each person should pay: {total:.2f}")
