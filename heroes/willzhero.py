"""TEMPLATE: copy this file, rename the copy (no leading underscore), make it yours.

Check your stats with:  python3 sandbox.py heroes/your_file.py
"""
from core.hero import Hero


class MyHero(Hero):
    NAME = "big hero"
    AUTHOR = "will z"
    MAX_HP = 1000
    SPEED = 100
    COLOUR = (144, 182, 212)
    SPECIAL_NAME = "Special"
    SPECIAL_COOLDOWN = 0.5      # seconds between uses

    def special(self, world):
        # Runs when the player presses SPACE. Make it worth pressing.
        self.heal(10000)
