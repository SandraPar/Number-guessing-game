import random

def number_guessing_game():
    # generate a random number between 1 and 100
    number_to_guess= random.randint(1, 100)
    
    #initialize the number of attempts
    attempts = 0
    
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number between 1 and 100.")
    
    while True:
        #ask the user for their guess
        user_guess = input("Take a guess: ")
        
        # check if the user wants to quit
        if user_guess.lower() == "quit":
            print("Okay, the number was {}. Thanks for playing!" .format(number_to_guess))
            break
        #try to convert the users guess into an integer
        try:
            user_guess = int(user_guess)
        except ValueError:
            print("That's not a valid number!")
            continue
        
        # increment the number of attempts
        attempts += 1
        
        # check if the users guess is correct
        if user_guess == number_to_guess:
            print("Congradulations! You found the number in {} attempts.".format(attempts))
            break
        elif user_guess < number_to_guess:
            print("Too low! Try again.")
        else:
            print("To high! Try again.")
            
if __name__ =="__main__":
    number_guessing_game()