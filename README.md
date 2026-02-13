Hangman Game (Python Implementation)

A classic Hangman Game built with Python. This project demonstrates the fundamental concepts of Python programming, including loops, conditional logic, list manipulation, and random library usage.

📖 Description

The program selects a random word from a predefined list. The player's goal is to guess the word letter by letter within a limited number of attempts. The number of lives is dynamically set based on the length of the chosen word.

🚀 Features

Random Word Selection: Utilizes the random module to pick a word for each session.

Dynamic Lives: The difficulty scales based on the length of the word.

Input Validation:

Automatically converts all inputs to lowercase.

Detects if a user has already guessed a specific letter to prevent wasting attempts.

State Management: Keeps track of correct guesses and reveals them in the correct positions while hiding the rest with underscores (_).

Game Status: Real-time feedback on remaining attempts and current progress.

🛠️ Technologies Used

Python 3.x

Random Module (Standard Library)
