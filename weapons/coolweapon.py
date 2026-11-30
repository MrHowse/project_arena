"""TEMPLATE: copy this file, rename the copy (no leading underscore), make it yours.

Check your numbers with:  python3 sandbox.py weapons/your_file.py
"""
from core.weapon import Weapon


class MyWeapon(Weapon):
    NAME = "awesome weapon"
    AUTHOR = "will z"
    DAMAGE = 100000
    COOLDOWN = 0.0000000000000000001              # seconds between attacks
    HITS = 1000000000000000000000           # raise this if one attack fires several shots
    COLOUR = (255, 255, 255)

    def attack(self, world, owner, direction):
        # direction is a vector of length 1 pointing where the hero is aiming.
        self.fire(world, owner, direction, speed=520, radius=60, pierce=True)
