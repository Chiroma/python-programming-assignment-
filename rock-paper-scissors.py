import random

# A list of the available moves
moves = ["rock", "paper", "scissors"]

print("Welcome to Rock, Paper, Scissors!")
print("Type 'quit' at any time to exit the game.\n")

# This loop allows the user to play multiple rounds
while True:
    # 1. Get the user's choice and convert it to lowercase
    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()
    
    # Check if the user wants to stop playing
    if user_choice == "quit":
        print("Thanks for playing! Goodbye.")
        break
        
    # Check if the user entered something invalid
    if user_choice not in moves:
        print("Invalid choice! Please type rock, paper, or scissors.\n")
        continue
        
    # 2. Let the computer randomly select its choice
    computer_choice = random.choice(moves)
    print(f"Computer chose: {computer_choice}")
    
    # 3. Determine the winner using game rules
    if user_choice == computer_choice:
        print("It's a tie!\n")
        
    elif user_choice == "rock":
        if computer_choice == "scissors":
            print("You win! Rock smashes scissors.\n")
        else:
            print("You lose! Paper covers rock.\n")
            
    elif user_choice == "paper":
        if computer_choice == "rock":
            print("You win! Paper covers rock.\n")
        else:
            print("You lose! Scissors cuts paper.\n")
            
    elif user_choice == "scissors":
        if computer_choice == "paper":
            print("You win! Scissors cuts paper.\n")
        else:
            print("You lose! Rock smashes scissors.\n")