# Cybertronian Message — a Wordle Clone

Guess the secret five-letter word in six tries. A Tkinter interface sends each guess to a Python game engine, which colours every letter:

- 🟩 right letter, right place
- 🟨 letter in the word, wrong place
- ⬜ letter not in the word

Guesses that are not five letters or not real words don't cost a try.

## Files

| File | Role |
|---|---|
| `interface.py` | Tkinter grid (6 rows × 5 letters) |
| `main.py` | Game logic: picks the word, scores guesses |
| `API_bonus.py` | Bonus: downloads the word list from the web |
| `words.txt` | Word list (one five-letter word per line) |

## Run

```bash
pip install numpy requests
python interface.py
```

## Tech stack

Python · Tkinter · NumPy
