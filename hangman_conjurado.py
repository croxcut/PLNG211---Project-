
import random
import time
import sys
import os

# ---------------- WORD BANK ----------------

WORDS = {
    "1": ("Animals", [
        "Rabbit", "Panda", "Cat", "Goat",
        "Butterfly", "owl", "BIRD"
    ]),
    "2": ("Subjects", [
        "Programming", "Math", "Science",
        "Foreign language", "PPGC", "LFAD", "PYTHON"
    ]),
    "3": ("General Words", [
        "ADVENTURE", "MYSTERY", "RAINBOW",
        "KEYBOARD", "NOTEBOOK", "LANTERN", "GUITAR"
    ])
}

# ---------------- HANGMAN DRAWINGS ----------------

HANGMAN = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========="""
]

TIME_LIMIT = 15
MAX_LIVES = 6

POINTS_PER_LETTER = 10
WRONG_GUESS_PENALTY = 5
TIMEOUT_PENALTY = 10
HINT_PENALTY = 15
WIN_BONUS = 50


# ---------------- TIMED INPUT ----------------

def input_with_timeout(prompt, timeout):
    print(prompt, end="", flush=True)
    start_time = time.monotonic()

    if os.name == "nt":
        import msvcrt

        typed_text = ""

        while time.monotonic() - start_time < timeout:
            if msvcrt.kbhit():
                character = msvcrt.getwch()

                if character in ("\r", "\n"):
                    print()
                    return typed_text

                elif character == "\003":
                    raise KeyboardInterrupt

                elif character == "\b":
                    if typed_text:
                        typed_text = typed_text[:-1]
                        print("\b \b", end="", flush=True)

                elif character.isprintable():
                    typed_text += character
                    print(character, end="", flush=True)

            time.sleep(0.05)

        print()
        return None

    else:
        import select

        remaining_time = max(
            0, timeout - (time.monotonic() - start_time)
        )

        ready, _, _ = select.select(
            [sys.stdin], [], [], remaining_time
        )

        if ready:
            return sys.stdin.readline().rstrip("\n")

        print()
        return None


# ---------------- DISPLAY WORD ----------------

def show_word(word, guessed_letters):
    display = []

    for character in word:
        if character == " ":
            display.append(" ")
        elif character in guessed_letters:
            display.append(character)
        else:
            display.append("_")

    return " ".join(display)


def is_word_complete(word, guessed_letters):
    return all(
        character == " " or character in guessed_letters
        for character in word
    )


# ---------------- PLAY GAME ----------------

def play_game():

    print("\n" + "=" * 48)
    print("       HANGMAN RUSH - WITH TIME PENALTY")
    print("=" * 48)

    print("\nCATEGORIES:")

    for key, (category_name, _) in WORDS.items():
        print(f"  {key}. {category_name}")

    choice = input("\nChoose category (1-3): ").strip()

    if choice not in WORDS:
        print("Invalid choice. Default: General Words.")
        choice = "3"

    category_name, word_list = WORDS[choice]
    word = random.choice(word_list).upper()

    guessed_letters = set()
    wrong_guesses = 0
    score = 0
    hint_used = False

    start_time = time.monotonic()

    print(f"\nCategory: {category_name}")
    print(f"Time limit: {TIME_LIMIT} seconds per guess")
    print(f"Wrong guess: -1 life and -{WRONG_GUESS_PENALTY} points")
    print(f"Timeout: -1 life and -{TIMEOUT_PENALTY} points")
    print(f"Hint: One use only, costs {HINT_PENALTY} points")

    print("Type one letter at a time, or type HINT.\n")

    while wrong_guesses < MAX_LIVES:

        if is_word_complete(word, guessed_letters):

            score += WIN_BONUS
            elapsed_time = int(time.monotonic() - start_time)

            print("\n" + "=" * 48)
            print("CONGRATULATIONS! YOU WIN!")
            print(f"The word was: {word}")
            print(f"Winning bonus: +{WIN_BONUS} points")
            print(f"Final score: {score}")
            print(f"Time used: {elapsed_time} seconds")
            print("=" * 48)

            return

        print(HANGMAN[wrong_guesses])

        print(f"\nWord: {show_word(word, guessed_letters)}")

        print(
            f"Lives left: {MAX_LIVES - wrong_guesses} | "
            f"Score: {score}"
        )

        print(
            "Guessed letters: "
            + (", ".join(sorted(guessed_letters))
               if guessed_letters else "None")
        )

        print(f"Hint available: {'Yes' if not hint_used else 'No'}")

        try:
            guess = input_with_timeout(
                f"\nGuess a letter ({TIME_LIMIT} seconds): ",
                TIME_LIMIT
            )

        except KeyboardInterrupt:
            print("\nGame stopped by the player.")
            return

        # TIMEOUT PENALTY

        if guess is None:

            wrong_guesses += 1
            score = max(0, score - TIMEOUT_PENALTY)

            print(
                f"\nTIME'S UP! -1 life and "
                f"-{TIMEOUT_PENALTY} points."
            )

            continue

        guess = guess.strip().upper()

        # HINT FEATURE

        if guess == "HINT":

            if hint_used:
                print("You have already used your hint.")
                continue

            unrevealed_letters = [
                character for character in word
                if character != " " and character not in guessed_letters
            ]

            if unrevealed_letters:

                hint_letter = unrevealed_letters[0]
                guessed_letters.add(hint_letter)
                hint_used = True

                score = max(0, score - HINT_PENALTY)

                print(
                    f"Hint revealed the letter '{hint_letter}'. "
                    f"-{HINT_PENALTY} points."
                )

            continue

        # INPUT VALIDATION

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input! Please enter ONE letter only.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another.")
            continue

        guessed_letters.add(guess)

        # CHECK GUESS

        if guess in word:

            occurrences = word.count(guess)
            earned_points = POINTS_PER_LETTER * occurrences

            score += earned_points

            print(
                f"Correct! '{guess}' appears {occurrences} time(s). "
                f"+{earned_points} points."
            )

        else:

            wrong_guesses += 1
            score = max(0, score - WRONG_GUESS_PENALTY)

            print(
                f"Wrong! '{guess}' is not in the word. "
                f"-1 life and -{WRONG_GUESS_PENALTY} points."
            )

    # GAME OVER

    print(HANGMAN[MAX_LIVES])

    print("\n" + "=" * 48)
    print("GAME OVER! YOU RAN OUT OF LIVES.")
    print(f"The correct word was: {word}")
    print(f"Final score: {score}")
    print("=" * 48)


# ---------------- MAIN PROGRAM ----------------

def main():

    print("\nWELCOME TO HANGMAN RUSH!")

    while True:

        play_game()

        again = input(
            "\nWould you like to play again? (Y/N): "
        ).strip().upper()

        while again not in ("Y", "N"):
            again = input("Please enter Y or N: ").strip().upper()

        if again == "N":

            print("\nThanks for playing Hangman Rush!")
            print("Goodbye!")

            break


if __name__ == "__main__":
    main()
                  
