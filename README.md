# 🔐 Password Strength Checker

A command-line Python tool that analyzes the strength of a password based on length, character variety, common password patterns, and repeated characters. Built as part of a cybersecurity course project.

---

## 📋 Features

- Checks password **length** and scores accordingly
- Detects use of **lowercase, uppercase, numbers, and special characters**
- Flags **commonly used weak passwords** (e.g. `password123`, `admin`)
- Detects **repeated characters** and **sequential patterns** (e.g. `aaa`, `123`, `abc`)
- Provides a final score out of 8 with a label: `WEAK`, `FAIR`, `STRONG`, or `VERY STRONG`
- Gives **actionable suggestions** to improve weak passwords
- Color-coded output in the terminal

---

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher
- No external libraries required — uses only the Python standard library

### Installation

```bash
# Clone the repository
git clone https://github.com/matbenso/password-strength-checker.git

# Navigate into the folder
cd password-strength-checker
```

### Usage

```bash
python password_checker.py
```

You will be prompted to enter a password. The tool will analyze it and display a detailed breakdown. Type `quit` to exit.

---

## 📸 Example Output

```
Welcome to the Password Strength Checker
Type 'quit' to exit.

Enter a password to check: MyP@ssw0rd!99

==================================================
       PASSWORD STRENGTH ANALYZER
==================================================

[Length]        Good length (13 chars)
[Variety]       4/4 character types used
[Patterns]      No obvious patterns detected

==================================================
Score:    8/8
Strength: VERY STRONG
==================================================

[✓] Great password! No major issues found.
```

---

## 🧠 How Scoring Works

| Check | Max Points |
|---|---|
| Password length | 3 |
| Character variety (lower, upper, digit, symbol) | 4 |
| No repeated/sequential patterns | 1 |
| **Total** | **8** |

| Score | Label |
|---|---|
| 0–2 | WEAK |
| 3–4 | FAIR |
| 5–6 | STRONG |
| 7–8 | VERY STRONG |

---

## 🔒 Cybersecurity Context

Weak passwords are one of the most common entry points for attackers. This tool demonstrates core concepts in:

- **Authentication security** — understanding what makes passwords strong or weak
- **Input validation** — analyzing strings programmatically
- **Security awareness** — educating users on better password habits

---

## 📁 File Structure

```
password-strength-checker/
├── password_checker.py   # Main script
└── README.md             # Project documentation
```

---

## 👤 Author

**matbenso** — Cybersecurity Student  
GitHub: [github.com/matbenso](https://github.com/matbenso)

---

## 📄 License

This project is open source and available under the [MIT License](https://opensource.org/licenses/MIT).
