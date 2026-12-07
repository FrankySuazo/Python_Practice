
# ==========================================
# SLOT MACHINE
# File: slot_machine.py
# ==========================================

# SECTION 1: IMPORTS
# Import the random module to generate random results.
import random


# SECTION 2: VARIABLES
# These are the symbols available in the slot machine.
symbols = ['🍒', '🍇', '🍉', '7️⃣']


# SECTION 3: FUNCTION DEFINITION
# This function handles one round of the slot machine.
def play():

    # Select 3 random symbols from the list.
    # k=3 means three selections, with repeats allowed.
    results = random.choices(symbols, k=3)

    # Display the selected symbols separated by pipes.
    print(" | ".join(results))

    # Check whether all three symbols are sevens.
    if results == ['7️⃣'] * 3:
        print("Jackpot! 💰")
    else:
        print("Thanks for playing!")


# SECTION 4: PROGRAM EXECUTION
# Keep playing until the player chooses N.
while True:

    # Call the function to play one round.
    play()

    # Ask the player whether to continue.
    player = input("Keep playing? Y or N: ").strip().upper()

    # Stop the loop if the player chooses N.
    if player == 'N':
        print("Game over!")
        break

    # Any response other than Y or N ends the game.
    elif player != 'Y':
        print("Invalid input. Game over!")
        break
