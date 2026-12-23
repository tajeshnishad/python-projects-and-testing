from random import choice

class RefoctringRW:

    def __init__(self,num_points = 5000):
        self.num_points = num_points
        self.x_points = [0]
        self.y_points = [0]

    def get_step(self):

        self.distance  = choice(range(1,8))
        self.direction = choice([-1,1])

        steps = self.distance * self.direction
        return steps

    def fill_walk(self):
        while len(self.x_points) < self.num_points:

            x_steps = self.get_step()
            y_steps = self.get_step()

            x = self.x_points[-1] + x_steps
            y = self.y_points[-1] + y_steps

            self.x_points.append(x)
            self.y_points.append(y)