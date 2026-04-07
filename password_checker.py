"""
Password Strength Checker
Author: matbenso
Description: A command-line tool that analyzes password strength based on
             length, complexity, and common password patterns.
"""

import re
import string
import sys


# List of commonly used weak passwords
COMMON_PASSWORDS = [
    "password", "123456", "password123", "admin", "letmein",
    "qwerty", "abc123", "monkey", "1234567890", "iloveyou",
    "welcome", "login", "passw0rd", "master", "dragon"
]


def check_length(password):
    """Check if password meets minimum length requirements."""
    length = len(password)
    if length < 8:
        return 0, f"Too short ({length} chars) — minimum is 8"
    elif length < 12:
        return 1, f"Acceptable length ({length} chars) — 12+ is recommended"
    elif length < 16:
        return 2, f"Good length ({length} chars)"
    else:
        return 3, f"Excellent length ({length} chars)"


def check_character_variety(password):
    """Check for use of different character types."""
    score = 0
    feedback = []

    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z)")

    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z)")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers (0-9)")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters (!@#$%^&*...)")

    return score, feedback


def check_common_passwords(password):
    """Check if password is in a list of common weak passwords."""
    if password.lower() in COMMON_PASSWORDS:
        return True
    return False


def check_repeated_chars(password):
    """Check for repeated characters or patterns."""
    # Check for 3+ repeated characters in a row
    if re.search(r'(.)\1{2,}', password):
        return False, "Avoid repeating characters (e.g. 'aaa', '111')"
    # Check for sequential numbers
    if re.search(r'(012|123|234|345|456|567|678|789)', password):
        return False, "Avoid sequential numbers (e.g. '123', '456')"
    # Check for sequential letters
    if re.search(r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', password.lower()):
        return False, "Avoid sequential letters (e.g. 'abc', 'xyz')"
    return True, None


def get_strength_label(score):
    """Convert numeric score to a strength label."""
    if score <= 2:
        return "WEAK", "\033[91m"       # Red
    elif score <= 4:
        return "FAIR", "\033[93m"       # Yellow
    elif score <= 6:
        return "STRONG", "\033[92m"     # Green
    else:
        return "VERY STRONG", "\033[92m"  # Green


def analyze_password(password):
    """Run all checks and return full analysis."""
    print("\n" + "="*50)
    print("       PASSWORD STRENGTH ANALYZER")
    print("="*50)

    total_score = 0
    suggestions = []

    # Check if it's a common password first
    if check_common_passwords(password):
        print("\n[!] This is a commonly used password. Choose something unique.\n")
        print("Strength: \033[91mWEAK\033[0m")
        print("="*50)
        return

    # Length check
    length_score, length_msg = check_length(password)
    total_score += length_score
    print(f"\n[Length]        {length_msg}")
    if length_score < 2:
        suggestions.append("Use at least 12 characters")

    # Character variety check
    variety_score, variety_feedback = check_character_variety(password)
    total_score += variety_score
    print(f"[Variety]       {variety_score}/4 character types used")
    suggestions.extend(variety_feedback)

    # Repeated characters check
    no_repeats, repeat_msg = check_repeated_chars(password)
    if no_repeats:
        total_score += 1
        print(f"[Patterns]      No obvious patterns detected")
    else:
        print(f"[Patterns]      Warning: {repeat_msg}")
        suggestions.append(repeat_msg)

    # Final score and label
    label, color = get_strength_label(total_score)
    print(f"\n{'='*50}")
    print(f"Score:    {total_score}/8")
    print(f"Strength: {color}{label}\033[0m")
    print(f"{'='*50}")

    # Print suggestions
    if suggestions:
        print("\n[Suggestions to improve your password:]")
        for i, tip in enumerate(suggestions, 1):
            print(f"  {i}. {tip}")
    else:
        print("\n[✓] Great password! No major issues found.")

    print()


def main():
    print("\nWelcome to the Password Strength Checker")
    print("Type 'quit' to exit.\n")

    while True:
        try:
            password = input("Enter a password to check: ")
            if password.lower() == 'quit':
                print("Goodbye!")
                sys.exit(0)
            if not password:
                print("Please enter a password.")
                continue
            analyze_password(password)
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()
