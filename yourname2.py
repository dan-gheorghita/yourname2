while True:  # Continuously loop until a condition is met
    print('Please enter your name.')  # Prompt user to input their name
    name = input()  # Get user input and store it in the 'name' variable
    if name == 'your name':  # Check if the input name matches the expected name
        break  # Exit the loop if the names match
print('Thank you!')  # Print a message after the loop ends