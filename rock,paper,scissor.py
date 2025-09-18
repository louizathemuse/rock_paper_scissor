import random

# Constants for choices
ROCK = 'R'
PAPER = 'P'
SCISSORS = 'S'

# Emoji display
emojis = {ROCK: '🪨', PAPER: '🗒️', SCISSORS: '✂️'}
choices = tuple(emojis.keys())  # ('R', 'P', 'S')

def get_user_choice():
    while True:
        user_input = input('Choose R, P, or S: ').strip().lower()
        if user_input == 'r':
            return ROCK
        elif user_input == 'p':
            return PAPER
        elif user_input == 's':
            return SCISSORS
        else:
            print('Invalid choice! Please type only R, P, or S.')

def display_choices(user_choice, computer_choice):
    print(f"You chose {emojis[user_choice]}, Computer chose {emojis[computer_choice]}.")

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or 
        (user_choice == SCISSORS and computer_choice == PAPER) or 
        (user_choice == PAPER and computer_choice == ROCK)
    ):
        print('You win!')
    else:
        print('You lose.')

def play_game():
    while True:
        user_choice = get_user_choice()
        computer_choice = random.choice(choices)

        display_choices(user_choice, computer_choice)
        determine_winner(user_choice, computer_choice)

        should_continue = input('Would you like to continue? (y/n): ').strip().lower()
        if should_continue == 'n':
            break

# Start the game
play_game()
