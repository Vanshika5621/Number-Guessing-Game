# 🎯 Number Guessing Game

A command-line game built with Python. The computer picks a secret number between 1 and 100, and you have 7 attempts to guess it.

## How it works
1. Enter your guess.
2. The game tells you if it is too low or too high.
3. Guess correctly within 7 attempts to win.

## Sample game
```
Guess a number (1-100): 50
Too low
Guess a number (1-100): 75
Too high
Guess a number (1-100): abc
Please enter a number.
Guess a number (1-100): 62
Correct! You took 3 attempts.
```

## Features
- Random secret number in every game
- Limit of 7 attempts
- Invalid input does not crash the game or use up an attempt

## How to run
```bash
python Game.py
```

## Concepts used
`random` module, `while` loop, `if / elif / else`, `try / except`, `break`, `continue`