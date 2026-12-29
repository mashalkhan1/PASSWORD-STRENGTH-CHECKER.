import string


def password_enter():
    password = input("Enter your password: ")
    return password


def password_check(password):
    points = 0

    if len(password) >= 8:
        points += 20

    if (any(char.islower() for char in password)
            and any(char.isupper() for char in password)):
        points += 20

    if any(char.isdigit() for char in password):
        points += 10

    if any(char in string.punctuation for char in password):
        points += 20

    if not any(char.isspace() for char in password):
        points += 10

    if all(password.count(char) <= 3 for char in password):
        points += 20

    return points


def password_strength_percentage(points):
    percentage = points
    print(f"Password strength percentage: {percentage}%")


def password_strength(password, points):
    if len(password) < 8 or points < 40:
        return "Weak"
    elif points < 80:
        return "Moderate"
    else:
        return "Strong"


def password_suggestions(password):
    suggestions = []

    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")

    if not (any(char.islower() for char in password)
            and any(char.isupper() for char in password)):
        suggestions.append("Include uppercase and lowercase letters.")

    if not any(char.isdigit() for char in password):
        suggestions.append("Include at least one digit.")

    if not any(char in string.punctuation for char in password):
        suggestions.append("Include a special character.")

    if any(char.isspace() for char in password):
        suggestions.append("Avoid spaces.")

    if not all(password.count(char) <= 3 for char in password):
        suggestions.append("Avoid excessive character repetition.")

    return suggestions


def main():
    password = password_enter()

    points = password_check(password)
    strength = password_strength(password, points)
    suggestions = password_suggestions(password)

    password_strength_percentage(points)
    print(f"Password strength: {strength}")

    if suggestions:
        print("--Suggestions--:")
        for suggestion in suggestions:
            print(suggestion)
    else:
        print("Your password meets all the checked criteria!")


main()
