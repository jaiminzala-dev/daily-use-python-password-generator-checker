# Daily-Use Python Password Generator & Checker

A beginner-friendly command-line project that generates random passwords and gives a basic, rule-based password strength assessment.

## Features
- Generates random passwords using Python's `secrets` module.
- Includes lowercase letters, uppercase letters, numbers, and symbols.
- Lets you choose a password length from 8 to 64 characters.
- Checks password length and character variety.
- Hides password input while checking.
- Works locally and does not save or transmit passwords.

## Requirements
- Python 3.8 or later
- No external libraries required

## Run the project
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python password_tool.py
```

On some systems, use `python3 password_tool.py`.

## Important security notes
- The strength checker is a simple educational rule-based checker. It does not estimate real-world crack time, check breached-password databases, or guarantee that a password is secure.
- Do not enter a password you currently use on an important account into software you do not trust. This project processes the entered value locally and does not store it.
- Use a reputable password manager to store unique passwords for your accounts.
- Never share generated passwords publicly or commit real passwords to GitHub.

## Learning outcomes
This project demonstrates Python functions, loops, conditionals, the `secrets` and `string` modules, and basic input handling.

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE).
