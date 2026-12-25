from random import randint

class Die:
    def __init__(self,die_sides = 6):
        self.die_sides = die_sides

    def roll_die(self):
        return randint(1,self.die_sides)
    