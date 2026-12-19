from password_validator import PasswordValidator

import pytest
@pytest.fixture
def validator():
    password = PasswordValidator()
    return password

def test_valid_password(validator):
    assert validator.validate("Python@2026") == True

def test_missing_digit_raises_error(validator):
    with pytest.raises(ValueError, match="Invalid Password"):
        validator.validate("PythonPass")

def test_locked_after_three_failure(validator):
    with pytest.raises(ValueError):
        validator.validate("1234")

    with pytest.raises(ValueError):
        validator.validate("pythonPass")

    with pytest.raises(ValueError):
        validator.validate("python123")

    with pytest.raises(RuntimeError,match="Password attempt is locked"):
        validator.validate("Python2026")

def test_special_case(validator):
    with pytest.raises(ValueError,match="Invalid admin code"):
        validator.reset_lock("Python2026")

    assert validator.validate("Python@2026") == True

def test_reset_lock_with_valid_code(validator):
    assert validator.reset_lock("ADMIN123") == True

    with pytest.raises(ValueError,match="Invalid Password"):
        validator.validate("Python2026")

def test_resest_lock_with_invalid_code_raises_error(validator):
    with pytest.raises(ValueError):
        validator.validate("WRONG")