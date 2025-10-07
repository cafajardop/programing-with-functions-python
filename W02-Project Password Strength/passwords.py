from pathlib import Path

LOWER = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p",
         "q","r","s","t","u","v","w","x","y","z"]
UPPER = [x.upper() for x in LOWER]
DIGITS = ["0","1","2","3","4","5","6","7","8","9"]
SPECIAL = ["!",'"',"#","$","%","&","'","(",")","*","+",",","-",".","/","[","]",
           "{","}","|",":",";","<",">","?","\\","`","~","_","@","^"]
BASE_DIR = Path(__file__).resolve().parent
WORDLIST = BASE_DIR / "wordlist.txt"
TOPPASSWORDS = BASE_DIR / "toppasswords.txt"


def word_in_file(word, filename, case_sensitive=False):
    """Returns True if 'word' appears in the file (one word per line).
    Case-sensitive matching if case_sensitive=True; otherwise, case-insensitive."""
    if not case_sensitive:
        word = word.lower()
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            w = line.strip()
            if not case_sensitive:
                w = w.lower()
            if word == w:
                return True
    return False

def word_has_character(word, character_list):
    """True if ANY character from 'word' is in 'character_list''."""
    for ch in word:
        if ch in character_list:
            return True
    return False

def word_complexity(word):
    """Add 1 for each type present (LOWER, UPPER, DIGITS, SPECIAL). Range 0–4."""
    score = 0
    if word_has_character(word, LOWER):  score += 1
    if word_has_character(word, UPPER):  score += 1
    if word_has_character(word, DIGITS): score += 1
    if word_has_character(word, SPECIAL): score += 1
    return score

def password_strength(password, min_length=10, strong_length=16):
    
    if word_in_file(password, WORDLIST, case_sensitive=False):
        print("Password is a dictionary word and is not secure.")
        return 0

    if word_in_file(password, TOPPASSWORDS, case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0

    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1

    # AQUÍ va la regla de longitud “> 15”
    if len(password) >= strong_length:   # 16 o más caracteres
        print("Password is long, length trumps complexity this is a good password.")
        return 5

    complexity = word_complexity(password)
    return 1 + complexity


def main():
    while True:
        pw = input("Enter a password (or 'q' to quit): ")
        if pw.lower() == "q":
            break
        score = password_strength(pw)
        print("Strength:", score)

if __name__ == "__main__":
    main()