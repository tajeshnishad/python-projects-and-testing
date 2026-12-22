from random import choice

class RandomWalkPractise:

    def __init__(self,total_numbers = 2000):
        self.total_numbers = total_numbers

        self.x_values = [0]
        self.y_values = [0]

    def take_walk(self):
        while len(self.y_values) < self.total_numbers:

            x_direction = choice([-1,1])
            x_distance = choice([-5,-3,-1,0,2,4,6,9])
            x_steps = x_direction * x_distance

            y_direction = choice([-1,1])
            y_distance = choice([-4,-2,-6,0,3,5,7,10])
            y_steps = y_direction * y_distance

            if x_steps == 0 and y_steps == 0:
                continue

            x= self.x_values[-1] + x_steps
            y= self.y_values[-1] + y_steps

            self.x_values.append(x)
            self.y_values.append(y)