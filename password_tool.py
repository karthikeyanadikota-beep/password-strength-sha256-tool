import hashlib
import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (!@#$ etc.).")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback

def hash_password_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()

user_password = input("Enter a password to test: ")
strength, tips = check_password_strength(user_password)
hashed = hash_password_sha256(user_password)

print(f"\nPassword Strength: {strength}")
if tips:
    print("Suggestions to improve:")
    for tip in tips:
        print(f" - {tip}")
print(f"SHA-256 Hash: {hashed}")
