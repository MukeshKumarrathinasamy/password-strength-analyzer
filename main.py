while True:

    password = input("Enter your password: ")

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    special_chars = "!@#$%^&*()-_=+[]{};:,.<>?/"

    # Check characters
    for ch in password:

        if ch.isupper():
            has_upper = True

        elif ch.islower():
            has_lower = True

        elif ch.isdigit():
            has_digit = True

        elif ch in special_chars:
            has_special = True

    # Score
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if has_upper:
        score += 1

    if has_lower:
        score += 1

    if has_digit:
        score += 1

    if has_special:
        score += 1

    # Result
    print("\nPassword Score:", score)

    if score <= 2:
        print("Weak Password")
        print("Try again\n")

    elif score <= 4:
        print("Medium Password")
        print("Try again\n")

    else:
        print("Strong Password")
        print("Password Accepted")
        break
