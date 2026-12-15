from bank_account import BankAccount
bank_account_holder = BankAccount('naveen',10000)

def test_deposit():
    bank_account_holder.deposit(5000)
    assert bank_account_holder.initial_balance == 15000

def test_valid_withdrawl():
    bank_account_holder.withdrawl(11000)
    assert bank_account_holder.initial_balance == 4000

print(bank_account_holder.initial_balance)

def test_zero_balance():
    bank_account_holder.withdrawl(4000)
    assert bank_account_holder.initial_balance == 0

def test_insufficient_balance():
    bank_account_holder.withdrawl(1000)
    assert bank_account_holder.initial_balance == "Insufficient Balance in account."