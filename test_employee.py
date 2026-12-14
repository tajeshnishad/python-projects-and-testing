from employee import Employee

def give_default_raise():
    employee = Employee('rahul','sharma',60000)
    employee.give_rise()
    assert employee.annual_salary == 65000

def test_give_custom_raise():
    employee = Employee('vaibhav','nishad',60000)
    employee.give_rise(amount=10000)
    assert employee.annual_salary == 70000
