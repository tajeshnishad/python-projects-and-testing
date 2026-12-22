from random import choice

class DroneDrift:

    def __init__(self,num_points = 2000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def stimulate_drift(self):

        while len(self.x_values) < self.num_points:

            x_direction = choice([1,1,-1])
            x_distance = choice ([0,1,2,3])
            x_steps = x_distance * x_direction

            y_direction = choice([1,-1])
            y_distance = choice([0,1,2])
            y_steps = y_distance * y_direction

            if x_steps == 0 and y_steps == 0:
                continue

            x = self.x_values[-1] + x_steps
            y = self.y_values[-1] + y_steps

            self.x_values.append(x)
            self.y_values.append(y)