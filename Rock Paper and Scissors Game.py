print('''========Welcome to the Rock Paper Scissors Game========
''')
import random


score = 0
    
for i in range(5):
    computer_number = random.randint(1, 3)

    if computer_number == 1:
        computer_choice = "rock"
    elif computer_number == 2:
        computer_choice = "paper"
    else:
        computer_choice = "scissors"

    user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

    if user_choice == computer_choice:
        print(f"Both chose {user_choice}. It's a tie!")
    elif user_choice == "rock" and computer_choice == "scissors":
        print("You chose Rock and computer chose Scissors. You win!")
        score +=1
    elif user_choice == "rock" and computer_choice == "paper":
        print("You chose Rock and computer chose Paper. You lose!")
    elif user_choice == "paper" and computer_choice == "rock":
        print("You chose Paper and computer chose Rock. You win!")
        score +=1
    elif user_choice == "scissors" and computer_choice == "paper":
        print("You chose Scissors and computer chose Paper. You win!")
        score +=1
    elif user_choice == "scissors" and computer_choice == "rock":
        print("You chose Scissors and computer chose Rock. You lose!")
    elif user_choice == "paper" and computer_choice == "scissors":
        print("You chose Paper and computer chose Scissors. You lose!")
    else:
        print("Invalid choice. Please choose rock, paper, or scissors.")

print(f"Your total score after 5 rounds is: {score}")

input("Press Enter to exit the game.")

