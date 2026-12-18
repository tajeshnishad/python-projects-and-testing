class PasswordValidator:
    def __init__(self,min_length = 8):
        self.min_length = min_length
        self.failed_attempts = 0
        self.is_lock = False

    def validate(self,password):
        if self.is_lock == True:
            return RuntimeError
        else:
            has_min_length = len(password) >= self.min_length
            has_digit = any(ch.isdigit() for ch in password)
            has_upper = any(ch.isupper() for ch in password)

            if has_min_length and has_digit and has_upper:
                self.failed_attempts = 0
                return True
            else:
                self.failed_attempts += 1
                if self.failed_attempts >= 3:
                    self.is_lock = True
                raise ValueError("Invalid Password")