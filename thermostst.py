class Thermostat:

    def __init__(self,current_temp = 22):
        self.current_temp = current_temp
        self.mode = 'auto'

    def set_temprature(self,temp):
        if temp < 10 or temp > 35:
            return ValueError
        else:
            self.current_temp = temp

    def set_mode(self,modes):
        if modes not in ('heat','cool','auto'):
            return ValueError
        self.mode = modes