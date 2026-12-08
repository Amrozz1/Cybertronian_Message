import os
import random
from collections import Counter

WORDS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.txt")
WORDS_URL = "https://drive.google.com/uc?export=download&id=1_Xcv1O9ytoVmIt00l6JzY5NltTdGuxWS"


def load_words():
    """Read the word list; download it once if words.txt is missing."""
    if not os.path.exists(WORDS_FILE):
        import requests
        text = requests.get(WORDS_URL, timeout=30).text
        with open(WORDS_FILE, "w") as f:
            f.write(text)
    with open(WORDS_FILE) as f:
        return [w.strip().lower() for w in f if len(w.strip()) == 5]


wordly = load_words()
set_message = set(wordly)  # fast lookup for "is this a real word?"


def pick_word():
    return random.choice(wordly)


def check_guess(guess, target):
    """Wordle scoring that handles repeated letters correctly."""
    colors = ["gray"] * len(guess)
    remaining = Counter()
    for i, (g, t) in enumerate(zip(guess, target)):
        if g == t:
            colors[i] = "green"
        else:
            remaining[t] += 1
    for i, g in enumerate(guess):
        if colors[i] != "green" and remaining[g] > 0:
            colors[i] = "yellow"
            remaining[g] -= 1
    return colors
