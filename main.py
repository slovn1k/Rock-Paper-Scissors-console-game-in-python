import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

rps = [rock, paper, scissors]
choose = input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors.\n")
if int(choose) < 0 or int(choose) > 2:
    print("Invalid number.")
else:
    print(rps[int(choose)])
    random_choise = random.randint(0, 2)
    computer_choice = rps[random_choise]
    print("Computer chose:\n")
    print(computer_choice)

    if int(choose) >= 3 or int(choose) < 0:
        print("You typed invalid number, you lose")
    elif int(choose) == 0 and random_choise == 2:
        print("You win!")
    elif random_choise == 0 and int(choose) == 2:
        print("You lose!")
    elif random_choise > int(choose):
        print("You lose!")
    elif int(choose) > random_choise:
        print("You win!")
    elif random_choise == int(choose):
        print("It's a draw!")
