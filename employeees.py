class Employee:
    
    def __init__(self,first_n,last_n,annual_salary):
        self.first_name = first_n
        self.last_name = last_n
        self.annual_salary = annual_salary

    def give_raise(self,money_raise = 5000):
        self.annual_salary += money_raise
        return self.annual_salary