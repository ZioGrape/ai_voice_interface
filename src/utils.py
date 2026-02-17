import os
import difflib

def clear_console():
    os.system("cls" if os.name == "nt" else "clear")

def similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b).ratio()

def fix_last_word(old: str, new: str) -> str:
    old_words = old.split()
    new_words = new.split()
    if not old_words or not new_words:
        return new
    if similarity(old_words[-1], new_words[-1]) > 0.65:
        new_words[-1] = old_words[-1]
    return " ".join(new_words)