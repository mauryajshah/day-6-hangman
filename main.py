import random
import os
import time

# =========================
# COLORS
# =========================
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"

# =========================
# CLEAR SCREEN
# =========================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# =========================
# TITLE
# =========================
TITLE = f"""{CYAN}{BOLD}

██╗  ██╗ █████╗ ███╗   ██╗ ██████╗ ███╗   ███╗ █████╗ ███╗   ██╗
██║  ██║██╔══██╗████╗  ██║██╔════╝ ████╗ ████║██╔══██╗████╗  ██║
███████║███████║██╔██╗ ██║██║  ███╗██╔████╔██║███████║██╔██╗ ██║
██╔══██║██╔══██║██║╚██╗██║██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║
██║  ██║██║  ██║██║ ╚████║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝

{RESET}
"""

# =========================
# HANGMAN STAGES
# =========================
stages = [
"""
  +-------+
  |       |
          |
          |
          |
          |
=============
""",
"""
  +-------+
  |       |
  O       |
          |
          |
          |
=============
""",
"""
  +-------+
  |       |
  O       |
  |       |
          |
          |
=============
""",
"""
  +-------+
  |       |
  O       |
 /|       |
          |
          |
=============
""",
"""
  +-------+
  |       |
  O       |
 /|\\      |
          |
          |
=============
""",
"""
  +-------+
  |       |
  O       |
 /|\\      |
 /        |
          |
=============
""",
"""
  +-------+
  |       |
  O       |
 /|\\      |
 / \\      |
          |
=============
"""
]

# =========================
# WORD DATABASE
# =========================
words = {
    "Animals": [
        "elephant",
        "giraffe",
        "penguin",
        "kangaroo",
        "dolphin"
    ],
    "Programming": [
        "python",
        "variable",
        "function",
        "algorithm",
        "developer"
    ],
    "Space": [
        "galaxy",
        "asteroid",
        "satellite",
        "planet",
        "nebula"
    ],
    "Gaming": [
        "minecraft",
        "fortnite",
        "valorant",
        "pokemon",
        "zelda"
    ]
}

# =========================
# WIN SCREEN
# =========================
WIN_ART = f"""{GREEN}

██╗   ██╗ ██████╗ ██╗   ██╗
╚██╗ ██╔╝██╔═══██╗██║   ██║
 ╚████╔╝ ██║   ██║██║   ██║
  ╚██╔╝  ██║   ██║██║   ██║
   ██║   ╚██████╔╝╚██████╔╝
   ╚═╝    ╚═════╝  ╚═════╝

YOU WIN!
{RESET}
"""

# =========================
# LOSE SCREEN
# =========================
LOSE_ART = f"""{RED}

 ██████╗  █████╗ ███╗   ███╗███████╗
██╔════╝ ██╔══██╗████╗ ████║██╔════╝
██║  ███╗███████║██╔████╔██║█████╗
██║   ██║██╔══██║██║╚██╔╝██║██╔══╝
╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗
 ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝

GAME OVER
{RESET}
"""

# =========================
# INTRO
# =========================
clear()
print(TITLE)

print(YELLOW + "Choose Difficulty" + RESET)
print("1. Easy")
print("2. Medium")
print("3. Hard")

difficulty = input("\nSelect: ")

if difficulty == "1":
    lives = 8
elif difficulty == "2":
    lives = 6
else:
    lives = 4

category = random.choice(list(words.keys()))
word = random.choice(words[category])

display = ["_" for _ in word]
guessed = []
score = 0
hint_used = False

# =========================
# GAME LOOP
# =========================
while True:

    clear()

    print(TITLE)

    print(f"{MAGENTA}Category:{RESET} {category}")
    print(f"{GREEN}Score:{RESET} {score}")
    print(f"{YELLOW}Lives:{RESET} {lives}")

    print(stages[6 - min(lives, 6)])

    print("\nWord:")
    print(" ".join(display))

    print("\nUsed Letters:")
    print(" ".join(sorted(guessed)))

    if "_" not in display:
        print(WIN_ART)
        print(f"Word was: {word}")
        break

    if lives <= 0:
        print(LOSE_ART)
        print(f"The word was: {word}")
        break

    print("\nType 'hint' for a hint.")

    guess = input("\nGuess a letter: ").lower()

    if guess == "hint":

        if hint_used:
            print("Hint already used.")
            time.sleep(1.5)
            continue

        hidden = []

        for i in range(len(word)):
            if display[i] == "_":
                hidden.append(i)

        if hidden:
            reveal = random.choice(hidden)
            display[reveal] = word[reveal]
            hint_used = True

            print(f"\nHint revealed: {word[reveal]}")
            time.sleep(2)

        continue

    if len(guess) != 1 or not guess.isalpha():
        print("Enter ONE letter.")
        time.sleep(1)
        continue

    if guess in guessed:
        print("Already guessed.")
        time.sleep(1)
        continue

    guessed.append(guess)

    if guess in word:

        count = 0

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
                count += 1

        score += count * 10

        print(GREEN + "\nCorrect!" + RESET)
        time.sleep(1)

    else:
        lives -= 1

        print(RED + "\nWrong!" + RESET)
        time.sleep(1)

print("\nThanks for playing!")
