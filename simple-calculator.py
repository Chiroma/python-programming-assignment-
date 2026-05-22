# --- Define our math functions ---

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    # Check for division by zero to prevent a crash
    if num2 == 0:
        return "Error! Division by zero is not allowed."
    return num1 / num2

# --- Main Calculator Loop ---
while True:
    print("\n--- Simple Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Quit")
    
    choice = input("Choose operation (1/2/3/4/5): ")
    
    if choice == "5":
        print("Goodbye!")
        break
        
    # Check if the user selected a valid menu option
    if choice in ["1", "2", "3", "4"]:
        # Get the two numbers from the user
        try:
            first_num = float(input("Enter first number: "))
            second_num = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input! Please enter numbers only.")
            continue
            
        # Perform the correct math operation based on the choice
        if choice == "1":
            print(f"Result = {add(first_num, second_num)}")
            
        elif choice == "2":
            print(f"Result = {subtract(first_num, second_num)}")
            
        elif choice == "3":
            print(f"Result = {multiply(first_num, second_num)}")
            
        elif choice == "4":
            print(f"Result = {divide(first_num, second_num)}")
            
    else:
        print("Invalid choice! Please select a number from 1 to 5.")