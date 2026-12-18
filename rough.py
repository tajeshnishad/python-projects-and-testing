def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return age

try:
    current_age = set_age(2)
    print(current_age)
except ValueError as e :
    print(f"Caught the error: {e}")