import pytest
from employeees import Employee

@pytest.fixture
def employee():
    employees = Employee('rakesh','sharma',450000)
    return employees

def test_give_default_raise(employee):
    annula_default_salary = employee.give_raise() 
    assert annula_default_salary == 455000

def test_give_custom_rise(employee):
    anuall_salary = employee.give_raise(50000)
    assert anuall_salary == 500000