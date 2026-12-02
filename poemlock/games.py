"""Pure game rules; solutions and the Wordle answer stay on the server."""

SUDOKU = (
    "530070000"
    "600195000"
    "098000060"
    "800060003"
    "400803001"
    "700020006"
    "060000280"
    "000419005"
    "000080079"
)

# A deliberately small, local Dutch dictionary. Extend this set for more guesses.
WORDS = set("appel avond baard beest blauw bloem bomen boven brief brood broek bruin buurt dacht dagen dakje delen dozen drank droom drink duurt dwars eerst eigen fiets fijne films flink fruit geeft geest geluk groen groep groot haard haast halen hangt haren heeft hemel hoofd houdt huizen ieder jaren jonge kaart kamer kerst kiest klaar klant klein kleur klomp klopt komen koopt kreeg kruid kruis kunst lacht langs laten later leert lezen licht lieve links lucht maand maakt maart meeuw mogen mooie nacht naast neemt nieuw nooit onder paard paars pakje peper plant plein polis praat prijs recht reden regen reist roede samen schat schelp schip schoen sinds slaap sliep smaak snoep sober speel spijt sport staat staal steen sterk stoel stoep stoom stopt straat taart tafel taken thuis trein trots trouw vaart vaker vanaf vindt vlieg vloer vroeg vuist wacht water weken welke weten wilde witte woord wordt zacht zagen zakje zeker zeven zomer zwart".split())
WORDS = {word for word in WORDS if len(word) == 5 and word.isascii() and word.isalpha()}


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
