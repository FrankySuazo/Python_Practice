
# ==========================================
# POKEDEX PROJECT
# File: pokedex.py
# ==========================================


# SECTION 1: CLASS DEFINITION
# A class is a blueprint for creating Pokemon objects.
# Each object will have its own attributes and can use
# the methods defined inside this class.

class Pokemon:

    # __init__ runs automatically when a new Pokemon object is created.
    # The parameters receive the information passed into Pokemon(...).
    # self refers to the specific object being created.
    def __init__(self, entry, name, types, description, is_caught):

        # Store the received values as attributes of the object.
        self.entry = entry              # Integer: Pokedex entry number
        self.name = name                # String: Pokemon's name
        self.types = types              # List: Pokemon's types
        self.description = description  # String: Pokemon description
        self.is_caught = is_caught      # Boolean: True or False

    # INSTANCE METHOD: speak()
    # Prints the name of whichever Pokemon calls this method.
    # self.name retrieves the name stored in that object.
    def speak(self):
        print(f"{self.name}! {self.name}!")

    # INSTANCE METHOD: display_details()
    # Displays the attributes of the current Pokemon object.
    def display_details(self):

        # Access the object's attributes using self.
        print(f"Entry Number: {self.entry}")
        print(f"Name: {self.name}")

        # join() combines the strings in the types list.
        # Example: ["Psychic", "Fairy"] becomes "Psychic, Fairy".
        print(f"Type: {', '.join(self.types)}")

        print(f"Description: {self.description}")

        # Check the Boolean attribute is_caught.
        # If True, execute the if block.
        # If False, execute the else block.
        if self.is_caught:
            print(f"{self.name} has already been caught!")
        else:
            print(f"{self.name} hasn't been caught yet!")


# ==========================================
# SECTION 2: OBJECT CREATION
# ==========================================

# Pokemon(...) creates a new object using the Pokemon class.
# Each argument matches a parameter in __init__, in order:
# entry, name, types, description, is_caught

# Object 1: Pikachu
pikachu = Pokemon(
    25,
    'Pikachu',
    ['Electric'],
    'It has small electric sacs on both its cheeks. If threatened, it looses electric charges from the sacs.',
    False  # Pikachu has not been caught
)

# Object 2: Gardevoir
gardevoir = Pokemon(
    282,
    'Gardevoir',
    ['Psychic', 'Fairy'],
    'To protect its Trainer, it will expend all its psychic power to create a small black hole.',
    True  # Gardevoir has been caught
)

# Object 3: Volcarona
volcarona = Pokemon(
    637,
    'Volcarona',
    ['Bug', 'Fire'],
    'Its burning body causes it to be unpopular in hot parts of the world, but in cold ones, Volcarona is revered as an embodiment of the sun.',
    True  # Volcarona has been caught
)


# ==========================================
# SECTION 3: METHOD CALLS
# ===========================================

# The syntax is object.method().
# Python automatically passes the object as self.
# Each object uses its own stored attributes.

# Call Pikachu's methods.
pikachu.speak()
pikachu.display_details()

# Call Gardevoir's methods.
gardevoir.speak()
gardevoir.display_details()

# Call Volcarona's methods.
volcarona.speak()
volcarona.display_details()
