from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .games import SUDOKU, WORDS, valid_sudoku, wordle_feedback
from .models import PlayerProgress, Poem, QuizQuestion, Task


def get_progress(user):
    progress, _ = PlayerProgress.objects.get_or_create(user=user)
    return PlayerProgress.objects.select_for_update().get(pk=progress.pk)


def finish(request, progress, task):
    if task.order not in progress.completed:
        progress.completed = sorted([*progress.completed, task.order])
        progress.save(update_fields=["completed"])
    messages.success(request, f"Goed gedaan! Je cijfer voor {task.get_order_display()} is {task.digit}.")
    return redirect("home")


@login_required
@require_http_methods(["GET"])
def home(request):
    progress, _ = PlayerProgress.objects.get_or_create(user=request.user)
    tasks = list(Task.objects.filter(order__in=[1, 2, 3]).order_by("order"))
    cards = [{"task": task, "done": task.order in progress.completed,
              "route": {1: "sudoku", 2: "wordle", 3: "quiz"}[task.order]}
             for task in tasks]
    return render(request, "poemlock/home.html", {
        "poem": Poem.objects.filter(active=True).first(),
        "cards": cards,
        "complete": len(tasks) == 3 and all(card["done"] for card in cards),
        "completed_count": sum(card["done"] for card in cards),
    })


@login_required
@require_http_methods(["GET", "POST"])
@transaction.atomic
def sudoku(request):
    task = get_object_or_404(Task, order=1)
    progress = get_progress(request.user)
    if 1 in progress.completed:
        return redirect("home")
    values = [request.POST.get(f"cell_{index}", "").strip() for index in range(81)]
    error = None
    if request.method == "POST":
        if valid_sudoku(values):
            return finish(request, progress, task)
        error = "Nog niet helemaal. Vul alle vakjes in en controleer elke rij, kolom en 3x3 blok."
    rows = []
    for row in range(9):
        cells = []
        for col in range(9):
            index = row * 9 + col
            given = SUDOKU[index]
            cells.append({"index": index, "row": row + 1, "col": col + 1,
                          "fixed": given != "0", "value": given if given != "0" else values[index],
                          "edge_right": col in (2, 5), "edge_bottom": row in (2, 5)})
        rows.append(cells)
    return render(request, "poemlock/sudoku.html", {"task": task, "rows": rows, "error": error})


@login_required
@require_http_methods(["GET", "POST"])
@transaction.atomic
def wordle(request):
    task = get_object_or_404(Task, order=2)
    progress = get_progress(request.user)
    if 2 in progress.completed:
        return redirect("home")
    answer = task.correct_answer.strip().lower()
    if len(answer) != 5 or not answer.isascii() or not answer.isalpha():
        return render(request, "poemlock/wordle.html", {"task": task, "configuration_error": True})
    if progress.wordle_word != answer:
        progress.wordle_word = answer
        progress.wordle_guesses = []
        progress.save(update_fields=["wordle_word", "wordle_guesses"])
    error = None
    if request.method == "POST":
        if request.POST.get("action") == "restart":
            if len(progress.wordle_guesses) >= 6:
                progress.wordle_guesses = []
                progress.save(update_fields=["wordle_guesses"])
            return redirect("wordle")
        guess = request.POST.get("guess", "").strip().lower()
        if len(progress.wordle_guesses) >= 6:
            error = "Alle zes de pogingen zijn gebruikt. Start een nieuwe ronde om het opnieuw te proberen."
        elif len(guess) != 5 or not guess.isascii() or not guess.isalpha():
            error = "Voer precies vijf letters in."
        elif guess not in WORDS and guess != answer:
            error = "Dat woord staat niet in onze woordenlijst. Probeer een ander woord."
        else:
            progress.wordle_guesses = [*progress.wordle_guesses, guess]
            progress.save(update_fields=["wordle_guesses"])
            if guess == answer:
                return finish(request, progress, task)
            return redirect("wordle")
    board = []
    keyboard = {}
    ranks = {"absent": 0, "present": 1, "correct": 2}
    for guess in progress.wordle_guesses:
        feedback = wordle_feedback(guess, answer)
        board.append([{"letter": letter.upper(), "state": state} for letter, state in zip(guess, feedback)])
        for letter, state in zip(guess, feedback):
            if letter not in keyboard or ranks[state] > ranks[keyboard[letter]]:
                keyboard[letter] = state
    board += [[{"letter": "", "state": "empty"} for _ in range(5)] for _ in range(6 - len(board))]
    keys = [[{"letter": letter.upper(), "state": keyboard.get(letter, "")} for letter in row]
            for row in ("qwertyuiop", "asdfghjkl", "zxcvbnm")]
    return render(request, "poemlock/wordle.html", {
        "task": task, "board": board, "keys": keys, "error": error,
        "lost": len(progress.wordle_guesses) >= 6,
        "attempt": len(progress.wordle_guesses) + 1,
    })


@login_required
@require_http_methods(["GET", "POST"])
@transaction.atomic
def quiz(request):
    task = get_object_or_404(Task, order=3)
    progress = get_progress(request.user)
    if 3 in progress.completed:
        return redirect("home")
    questions = list(QuizQuestion.objects.order_by("order"))
    configured = len(questions) == 3 and {q.order for q in questions} == {1, 2, 3}
    error = None
    selected = {}
    if request.method == "POST" and configured:
        selected = {q.pk: request.POST.get(f"question_{q.pk}", "") for q in questions}
        if all(selected[q.pk] == q.correct_option for q in questions):
            return finish(request, progress, task)
        error = "Nog niet alle antwoorden zijn goed. Kijk er nog eens naar en probeer het opnieuw."
    items = [{"question": q, "options": [
        {"key": key, "label": label, "selected": selected.get(q.pk) == key}
        for key, label in (("a", q.option_a), ("b", q.option_b), ("c", q.option_c))]}
        for q in questions]
    return render(request, "poemlock/quiz.html", {
        "task": task, "items": items, "configuration_error": not configured, "error": error,
    })
