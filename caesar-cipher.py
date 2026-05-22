def caesar_cipher(text, shift, mode):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    
    # Adjust shift for decryption
    if mode == "d":
        shift = -shift
        
    # Loop through each character in the message
    for char in text:
        # Check if the character is a letter
        if char.lower() in alphabet:
            # Find the letter's current position (0 to 25)
            original_position = alphabet.index(char.lower())
            
            # Calculate the new position, wrapping around if it goes past Z
            new_position = (original_position + shift) % 26
            
            # Get the new letter
            new_char = alphabet[new_position]
            
            # Keep the original letter's capitalization
            if char.isupper():
                result += new_char.upper()
            else:
                result += new_char
        else:
            # If it's a space, number, or punctuation, leave it exactly as it is
            result += char
            
    return result

# --- Main Program Loop ---
print("--- Caesar Cipher Program ---")

while True:
    choice = input("Enter e to encrypt, d to decrypt, or q quit? ").lower()
    
    if choice == "q":
        print("Goodbye!")
        break
        
    if choice in ["e", "d"]:
        message = input("Enter your message: ")
        
        # Get the shift value and make sure it's a number
        try:
            shift_value = int(input("Enter shift value (a number): "))
        except ValueError:
            print("Please enter a valid whole number for the shift value.\n")
            continue
            
        # Run the function and show the output
        res = 'encrypt' if choice == 'e' else 'decrypt'
        processed_message = caesar_cipher(message, shift_value, choice)
        print(f"Result ({res}ed): {processed_message}\n")
    else:
        print("Invalid option! Please type 'e to encrypt', 'd to decrypt', or 'q to quit'.\n")