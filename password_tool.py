"""
Daily-Use Python Password Generator & Checker
A beginner-friendly command-line tool for creating and checking passwords.

Privacy note: Passwords are checked locally and are never saved or transmitted.
"""

import secrets
import string
import getpass


def generate_password(length=16):
    """Generate a password containing lowercase, uppercase, digits and symbols."""
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")

    groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        "!@#$%^&*()-_=+",
    ]

    # Guarantee at least one character from each group.
    password_chars = [secrets.choice(group) for group in groups]
    all_chars = "".join(groups)
    password_chars.extend(secrets.choice(all_chars) for _ in range(length - 4))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def check_password_strength(password):
    """Return a simple rule-based strength assessment and improvement tips."""
    score = 0
    tips = []

    if len(password) >= 12:
        score += 1
    else:
        tips.append("Use at least 12 characters.")

    if any(char.islower() for char in password):
        score += 1
    else:
        tips.append("Add lowercase letters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        tips.append("Add uppercase letters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        tips.append("Add numbers.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        tips.append("Add symbols.")

    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Moderate"
    else:
        label = "Strong"

    return label, tips


def main():
    print("=" * 48)
    print(" DAILY-USE PASSWORD GENERATOR & CHECKER")
    print("=" * 48)

    while True:
        print("\n1. Generate a password")
        print("2. Check password strength")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            try:
                length_text = input("Password length (8-64, default 16): ").strip()
                length = 16 if not length_text else int(length_text)
                if not 8 <= length <= 64:
                    print("Please choose a length between 8 and 64.")
                    continue
                print("\nGenerated password:", generate_password(length))
                print("Tip: Save it in a trusted password manager.")
            except ValueError:
                print("Please enter a valid number between 8 and 64.")

        elif choice == "2":
            password = getpass.getpass("Enter a password to check (hidden): ")
            label, tips = check_password_strength(password)
            print(f"\nRule-based strength result: {label}")
            if tips:
                print("Suggestions:")
                for tip in tips:
                    print("-", tip)
            else:
                print("Good work! The password meets all checked rules.")
            print("Note: This is a basic rule checker, not a guarantee of security.")

        elif choice == "3":
            print("Thank you for using the password tool. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
