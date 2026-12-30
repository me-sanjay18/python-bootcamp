# Practice: Sum & Single-Use Check

# Starting Generator
evens = (n for n in [1, 2, 3, 4] if n % 2 == 0)

# Task 1: Find the Sum (first pass)
print("First sum:", sum(evens))

# Task 2: Predict Second Sum (generator is now exhausted, so it returns 0)
print("Second sum:", sum(evens))
