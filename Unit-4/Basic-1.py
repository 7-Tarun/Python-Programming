# Assertions

# raise: Manually triggers an exception (e.g., invalid age or negative balance).
# assert: Checks a condition; raises AssertionError if the condition is False.

# 1. raise example
age = int(input("Enter your age: "))
if age < 18:
    raise ValueError("Age Must be 18 or above!")        # The program terminates after the raise.
print("You are adult: ",age)

# 2. assert example
marks = int(input("Enter your Marks: "))
assert 0 <= marks <= 100, "Marks must be within 0 to 100!"
print("Valid Marks: ",marks)