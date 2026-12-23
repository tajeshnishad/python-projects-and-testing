# Molecular motion 
from random import choice

class MolecularMotion:

    def __init__(self,num_points=5_000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def random_motion(self):
        while len(self.x_values) < self.num_points:

            x_direction = choice([1])
            x_motion = choice(range(0,5))
            x_steps = x_direction * x_motion

            y_direction = choice([-1,1])
            y_motion = choice(range(0,5))
            y_steps = y_direction * y_motion

            if x_steps == 0 and y_steps == 0:
                continue

            x= self.x_values[-1] + x_steps
            y= self.y_values[-1] + y_steps

            self.x_values.append(x)
            self.y_values.append(y)