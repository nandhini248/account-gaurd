import getpass
import string

def check_password(password):
    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    print("\nPassword Strength:")

    if score <= 2:
        print("Weak")
    elif score <= 4:
        print("Moderate")
    else:
        print("Strong")

    print("\nRecommendations:")
    if suggestions:
        for item in suggestions:
            print("-", item)
    else:
        print("Good password characteristics!")

password = getpass.getpass("Enter a test password: ")
check_password(password)
