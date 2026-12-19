class PasswordValidator:

    def __init__(self,min_length = 8,require_special = False,failed_attempts = 0,is_locked = False):
        self.min_length = min_length
        self.require_special = require_special
        self.failed_attempts = failed_attempts
        self.is_locked = is_locked

    def validate(self,password):
        if self.is_locked is True:
            raise ValueError("Account Locked")

        has_upper_case = any(ch.isupper() for ch in password)
        has_digits = any(ch.isdigit() for ch in password)
        has_min_length = len(password)
        has_special_char = any(ch in "!@#$%^&*" for ch in password)

        if has_min_length < 8:
            raise ValueError("Password length is too short.")

        if has_min_length and has_digits and has_special_char and has_upper_case :
            self.failed_attempts = 0
            return True
        else:
            self.failed_attempts += 1
            if self.failed_attempts >= 3:
                self.is_locked = True
                raise RuntimeError("Password attempt is locked")
            else:
                raise ValueError("Invalid Password")

    def reset_lock(self,admincode = "ADMIN123"):
        if admincode != "ADMIN123":
            raise ValueError("Invalid admin code")
        else:
            self.is_locked = False
            self.failed_attempts = 0
            return True