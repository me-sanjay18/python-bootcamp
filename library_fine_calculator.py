# Library Late Fee Calculator


def calculate_fine(days_late, book_type="standard", is_premium=False):
    # Start with 0 fine
    fine = 0

    if days_late <= 0:
        return 0

    # Check the book type and calculate the base fine
    if book_type == "standard":
        if days_late <= 5:
            fine = days_late * 5
        else:
            first_five_days = 5 * 5
            extra_days = (days_late - 5) * 10
            fine = first_five_days + extra_days

    elif book_type == "reference":
        fine = days_late * 20

    else:
        print("Invalid book type!")
        return 0

    # Apply 20% discount for premium members
    if is_premium == True:
        discount = fine * 0.20
        fine = fine - discount

    return fine


# --- Test Cases ---

# 1. Default values (standard book, non-premium)
print("3 days late (default):", calculate_fine(3))
print("7 days late (default):", calculate_fine(7))

# 2. Standard books
print("0 days late, standard:", calculate_fine(0, "standard", False))
print("5 days late, standard:", calculate_fine(5, "standard", False))
print("8 days late, standard:", calculate_fine(8, "standard", False))
print("8 days late, standard, premium:", calculate_fine(8, "standard", True))

# 3. Reference books
print("4 days late, reference:", calculate_fine(4, "reference", False))
print("4 days late, reference, premium:", calculate_fine(4, "reference", True))
print("10 days late, reference, premium:", calculate_fine(10, "reference", True))
