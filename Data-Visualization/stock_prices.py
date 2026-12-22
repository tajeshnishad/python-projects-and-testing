from random import choice

class StockSim:

    def __init__(self,days=365,start_price = 100):
        self.day = days
        self.day_numbers = [0]
        self.prices = [start_price]

    def simulate(self):
        while len(self.prices) < self.day:

            daily_change = choice([-5,-3,-1,0,1,2,4,6])

            new_price = self.prices[-1] + daily_change

            if new_price < 1:
                new_price = 1

            self.prices.append(new_price)