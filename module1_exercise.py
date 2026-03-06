class Character:

    ACCEPTED_CHARACTERS = ["warrior", "mage", "rogue"]

    def __init__(self, character_name, character_class, character_health):
        self.character_name = character_name
        self.character_class = character_class
        self.character_health = character_health

        self.character_class_validator()

    @property
    def character_name(self):
        return self._character_name
    
    @character_name.setter
    def character_name(self, value):
        if len(value) == 0:
            raise ValueError("Character name cannot be empty!")
        self._character_name = value

    @property
    def character_class(self):
        return self._character_class
    
    @character_class.setter
    def character_class(self, value):
        if len(value) == 0:
            raise ValueError("Character class cannot be empty!")
        self._character_class = value

    @property
    def character_health(self):
        return self._character_health
    
    @character_health.setter
    def character_health(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Character health must be a number!")
        
        if value < 0:
            value = 0

        self._character_health = value

# Methods

    def character_class_validator(self):
        class_lower = self.character_class.lower()
        if class_lower not in Character.ACCEPTED_CHARACTERS:
            print(f"{self.character_class} is not an accepted class. Defaulting to Warrior.")
            self.character_class = "Warrior"
        else:
            self.character_class = class_lower

    def is_dead(self):
        if self.character_health <= 0:
            self.character_health = 0
            return "You have died!"
        return "Character is still alive."
    
bob = Character("Bob", "bard", 100)

bob.character_health -= 50
print("\nBob's health after first encounter:", bob.character_health)
print("\n", bob.is_dead())

bob.character_health -= 60
print("\nBob's health after second encounter:", bob.character_health)
print("\n", bob.is_dead())

print("\nBob's Class: ", bob.character_class)
print("\nBob's Health: ", bob.character_health)