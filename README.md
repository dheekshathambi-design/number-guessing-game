# Number Guessing Game 🎯

A web-based Number Guessing Game developed using Python and Django. The application generates a random secret number between 1 and 100, and the user tries to guess it with the help of hints.

## Project Overview

The Number Guessing Game is a beginner-friendly web application developed to understand Django, backend logic, frontend integration, and session management.

## Features

- Random number generation between 1 and 100.
- User input through an HTML form.
- Hints for guesses that are too high or too low.
- Attempt counter to track guesses.
- Input validation.
- Congratulations message when the correct number is guessed.
- Restart functionality to begin a new game.
- Session management to maintain game data.
- Responsive lavender-themed user interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML | Webpage structure |
| CSS | Styling and design |
| SQLite | Database and session storage |
| VS Code | Code editor |

## Project Structure

```text
number_guessing_game/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── game/
│   ├── migrations/
│   ├── static/
│   │   └── game/
│   │       └── style.css
│   ├── templates/
│   │   └── game/
│   │       └── game.html
│   ├── urls.py
│   └── views.py
│
├── venv/
├── db.sqlite3
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dheekshathambi-design/number-guessing-game.git
```

### 2. Navigate to the project folder

```bash
cd number_guessing_game
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Django

```bash
python -m pip install django
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the following URL in your browser:

`http://127.0.0.1:8000/`

## How to Play

1. Open the application.
2. Enter a number between 1 and 100.
3. Click the Guess button.
4. Follow the hints to find the secret number.
5. Guess correctly to complete the game.
6. Click Restart Game to start a new game.

## Future Enhancements

- Add different difficulty levels.
- Introduce a leaderboard.
- Store player statistics.
- Improve the user experience with additional features.

## Author

Developed as a Python and Django mini-project to strengthen practical web development skills.