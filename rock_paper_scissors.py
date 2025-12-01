import random

print("Welcome to Rock, Paper, Scissors Game")
options = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0
while True:
    user_choice = input("Enter rock, paper, or scissors (or 'quit' to exit): ").lower()
    
    if user_choice not in options:
        print("Invalid choice. Please try again.")
        continue

    computer_choice = random.choice(options)
    print(f"You chose: {user_choice}")  
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif ((user_choice == "rock" and computer_choice == "scissors") or 
         (user_choice == "paper" and computer_choice == "rock") or
         (user_choice == "scissors" and computer_choice == "paper")
         ):

        print("You win this round")
        user_score += 1
    else:
        print("Computer wins this round")
        computer_score += 1 
        
    print(f"Score => You: {user_score}, Computer: {computer_score}\n")

    again = input("Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing! Goodbye.")
        break