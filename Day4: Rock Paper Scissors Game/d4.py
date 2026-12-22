# Rock, Paper, Scissors Game ! 

import numpy.random as rd

print("Let's play Rock, Paper, Scissors!")
print("What do you choose ? 1: Rock; 2: Paper; 3: Scissors")
number = int(input("1-2-3:"))
bot = rd.randint(1,3)

rock = r"""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = r"""
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""

scissors =r"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
    

while number > 3 or number < 1:
    print("Error, you need to choose a number between 1 and 3. Please try again.")
    number = int(input("1-2-3:"))


# Player turn
if number == 1:
    print(f"You choose Rock. {rock}")
elif number == 2:
    print(f"You choose Paper. {paper}")
else:
    print(f"You choose Scissors. {scissors}")

#Bot turn
if bot == 1:
    print(f"The bot choose Rock. {rock}")
elif bot == 2:
    print(f"The bot choose Paper. {scissors}")
else:
    print(f"The bot choose Scissors. {scissors}")

#Result
if number == 1:
    if bot == 1:
        print("It's a draw!")
    elif bot == 2:
        print("The bot win... Try again!")
    else:
        print("Congrats, you win!")
elif number == 2:
    if bot == 1:
        print("Congrats, you win!")
    elif bot == 2:
        print("It's a draw!")
    else:
        print("The bot win... Try again!")
else:
    if bot == 1:
        print("The bot win... Try again!")
    elif bot == 2:
        print("Congrats, you win!")
    else:
        print("It's a draw!")
