"""Pure game rules; solutions and the Wordle answer stay on the server."""

from pathlib import Path

SUDOKU = (
    "530078010"
    "600195300"
    "098300060"
    "800760003"
    "406803001"
    "700020056"
    "061000280"
    "000419005"
    "300080079"
)

WORD_LIST_PATH = Path(__file__).with_name("data") / "dutch_five_letter_words.txt"
WORDS = frozenset(
    word.strip().lower()
    for word in WORD_LIST_PATH.read_text(encoding="utf-8").splitlines()
    if len(word.strip()) == 5 and word.strip().isascii() and word.strip().isalpha()
)


def valid_sudoku(values):
    if len(values) != 81 or any(value not in "123456789" or len(value) != 1 for value in values):
        return False
    if any(given != "0" and given != values[index] for index, given in enumerate(SUDOKU)):
        return False
    groups = [values[row * 9:row * 9 + 9] for row in range(9)]
    groups += [[values[row * 9 + col] for row in range(9)] for col in range(9)]
    groups += [[values[(row + dr) * 9 + col + dc] for dr in range(3) for dc in range(3)]
               for row in (0, 3, 6) for col in (0, 3, 6)]
    return all(set(group) == set("123456789") for group in groups)


def wordle_feedback(guess, answer):
    """Consume exact matches before allocating duplicate-letter matches."""
    result = ["absent"] * 5
    remaining = list(answer)
    for index, letter in enumerate(guess):
        if letter == answer[index]:
            result[index] = "correct"
            remaining[index] = None
    for index, letter in enumerate(guess):
        if result[index] != "correct" and letter in remaining:
            result[index] = "present"
            remaining[remaining.index(letter)] = None
    return result
