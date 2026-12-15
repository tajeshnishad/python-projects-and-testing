class BankAccount:
    def __init__(self,name,initial_balance):
        self.name = name
        self.initial_balance = initial_balance

    def deposit(self,add_amount):
        self.initial_balance += add_amount

    def withdrawl(self,withdrawl):
        if withdrawl > self.initial_balance:
            self.initial_balance = "Insufficient Balance in account."
        else:
            self.initial_balance -= withdrawl
    