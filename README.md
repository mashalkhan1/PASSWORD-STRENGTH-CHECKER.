# Password Strength Checker 🔐

A beginner-friendly Python project that evaluates password strength using six security criteria. It calculates a score out of 100, classifies the password as Weak, Moderate, or Strong, and provides suggestions to improve its strength.

This repository contains **two versions** of the same project:

1. `main.py` — the original command-line Python version.
2. `app.py` — the Streamlit web application version.

## Features

- Accepts password input from the user.
- Checks password length.
- Checks for both uppercase and lowercase letters.
- Detects digits and special characters.
- Checks whether the password contains whitespace.
- Identifies excessive character repetition.
- Calculates a password score out of 100.
- Displays the password strength percentage.
- Classifies passwords as Weak, Moderate, or Strong.
- Provides suggestions based on unmet security criteria.
- Displays a success message when all criteria are met.
- Includes an interactive Streamlit interface with a dark charcoal theme, lime-green accents, password analysis, security checklist, recommendations, and a reset button.

## Scoring System

| Security Criterion | Points |
|---|---:|
| At least 8 characters | 20 |
| Contains both lowercase and uppercase letters | 20 |
| Contains at least one digit | 10 |
| Contains at least one punctuation character | 20 |
| Contains no whitespace | 10 |
| No character appears more than 3 times | 20 |
| **Maximum Score** | **100** |

## Password Classification

- **Weak:** Fewer than 8 characters or a score below 40.
- **Moderate:** Score between 40 and 79.
- **Strong:** Score of 80 or above.

## Project Structure

```text
Password-Strength-Checker/
├── main.py
├── app.py
├── requirements.txt
└── README.md
```

## Run the Original Python Version

No external packages are required for `main.py`.

Open a terminal in the project folder and run:

```bash
python main.py
```

On some Windows installations, use:

```bash
py main.py
```

## Run the Streamlit Version

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
streamlit run app.py
```

The application should open in your browser.

## Deploy the Streamlit Application

1. Upload all four project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Create a new application.
5. Select your repository.
6. Set `app.py` as the main file.
7. Deploy your application.

## Concepts Used

- Python functions
- Conditional statements (`if`, `elif`, `else`)
- Loops
- Lists and `append()`
- `any()` and `all()`
- String methods (`islower()`, `isupper()`, `isdigit()`, `isspace()`)
- String counting using `count()`
- Python's `string` module
- Streamlit components and interface design

## Important Note

This project uses a simplified scoring system to demonstrate basic password-strength checks. Its score is not a guarantee of real-world password security and does not check whether a password has appeared in a data breach. Avoid entering real or reused passwords into a demo application.
