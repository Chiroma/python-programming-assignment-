import random

print("--- Number Guessing Game ---")
print("I am thinking of a number between 1 and 100.")

# The computer picks a secret random number
secret_number = random.randint(1, 100)

# Initialize the attempt counter
attempts = 0

# This "flag" tracks if it's the player's very first attempt
first_guess = True

# Start a loop that runs until the user guesses correctly
while True:
    # 1. Choose the prompt text based on whether it's the first guess or not
    if first_guess:
        prompt_text = "Guess a number between 1 and 100: "
    else:
        prompt_text = "Guess again: "
        
    # Get the user's guess using our dynamic prompt text
    try:
        user_guess = int(input(prompt_text))
    except ValueError:
        print("Please enter a valid whole number!\n")
        continue
        
    # As soon as they make a valid input, it's no longer the first guess
    first_guess = False
    
    # Increment the attempt counter by 1
    attempts += 1
    
    # Check the guess against the secret number
    if user_guess < secret_number:
        print("Too low!\n")
        
    elif user_guess > secret_number:
        print("Too high!\n")
        
    else:
        # The guess is correct! Break out of the loop
        print(f"Correct! You guessed the number in {attempts} attempts.")
        break