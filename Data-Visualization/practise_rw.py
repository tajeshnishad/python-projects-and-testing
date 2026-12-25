from random import choice

class RandomWalk:

    def __init__(self,num_points=5000):
        self.num_points = num_points
        self.x_value = [0]
        self.y_value = [0]

    def rand_walk(self):
        while len(self.x_value) < self.num_points:

            x_direction = choice([-1,1])
            x_distance = choice([0,1,2,3,4,])
            x_steps = x_direction * x_distance

            y_direction = choice([-1,1])
            y_distnce = choice(range(0,5))
            y_steps = y_direction * y_distnce

            if x_steps == 0 and y_steps == 0:
                continue

            x = self.x_value[-1] + x_steps
            y = self.y_value[-1] + y_steps

            self.x_value.append(x)
            self.y_value.append(y)