import pytest
from validator import PasswordValidator

@pytest.fixture
def validator():
    pass_validator = PasswordValidator()
    return pass_validator

def test_valid_password(validator):
    assert validator.validate("Python2026") == True 

def test_missing_didgit_raise_value_error(validator):
    with pytest.raises(ValueError):
        validator.validate("pythonPass")
    