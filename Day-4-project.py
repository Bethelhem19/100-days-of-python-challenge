# rock paper scissors game
choices = ["rock", "paper", "scissors"]
user_choice = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")
computer_choice = random.randint(0, 2)

print(f"User chose {choices[int(user_choice)]}")
print(f"Computer chose {choices[computer_choice]}")

if int(user_choice) == computer_choice:
    print("It's a draw!")
elif (int(user_choice) == 0 and computer_choice == 2) or (int(user_choice) == 1 and computer_choice == 0) or (int(user_choice) == 2 and computer_choice == 1):
    print("You win!")
else:
    print("You lose!")
print("Game Over!")
