def validate(password):
        # if self.is_locked is True:
        #     raise ValueError("Account Locked")

        has_upper_case = any(ch.isupper() for ch in password)
        has_digits = any(ch.isdigit() for ch in password)
        has_min_length = len(password) >=8
        has_special_char = any(ch in "!@#$%^&*" for ch in password)

        if not has_min_length:
             raise ValueError("Password is too short.")

        if has_min_length and has_digits and has_special_char and has_upper_case:
            # self.failed_attempts = 0
            return f"Good Password"
        else:
            return f"Invalid pwd"

print(validate("Python@2026"))