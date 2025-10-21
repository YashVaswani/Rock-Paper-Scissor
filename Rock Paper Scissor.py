import random

def play_game():
    print(" Welcome to Rock-Paper-Scissors!")
    choices = ["rock", "paper", "scissors"]

    user_score = 0
    computer_score = 0

    while True:
        user_choice = input("\nEnter your choice (rock, paper, scissors): ").lower()
        
        if user_choice not in choices:
            print(" Invalid choice. Please choose rock, paper, or scissors.")
            continue

        computer_choice = random.choice(choices)
        print(f" Computer chose: {computer_choice}")

        if user_choice == computer_choice:
            print("It's a tie!")
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            print(" You win this round!")
            user_score += 1
        else:
            print(" Computer wins this round!")
            computer_score += 1

        print(f" Score -> You: {user_score} | Computer: {computer_score}")

        play_again = input("\nDo you want to play another round? (yes/no): ").lower()
        if play_again != "yes":
            print("\n Final Scorecard:")
            print(f" You: {user_score} | Computer: {computer_score}")
            if user_score > computer_score:
                print(" You are the Champion!")
            elif user_score < computer_score:
                print(" Computer is the Champion!")
            else:
                print(" It's an overall Tie!")
            break

play_game()
