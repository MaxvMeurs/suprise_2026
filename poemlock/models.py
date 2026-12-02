from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django.db import models


class Poem(models.Model):
    title = models.CharField(max_length=200, default="Gedicht")
    body = models.TextField(help_text="Vul hier het gedicht in dat je wilt tonen.")
    active = models.BooleanField(default=True, help_text="Alleen het meest recente actieve gedicht wordt getoond.")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({'actief' if self.active else 'inactief'})"


class Task(models.Model):
    order = models.PositiveSmallIntegerField(unique=True, choices=[(1, "Sudoku"), (2, "Wordle"), (3, "Fun facts")], validators=[MinValueValidator(1), MaxValueValidator(3)], help_text="Fixed code position; games can be played in any order.")
    question = models.TextField(help_text="De vraag/opdracht zoals getoond aan de gebruiker.")
    correct_answer = models.CharField(max_length=200, blank=True, help_text="For Wordle: a five-letter word using A-Z. Not used for the other games.")
    digit = models.CharField(max_length=1, validators=[RegexValidator(r"^[0-9]$", "Enter one digit from 0 to 9.")], help_text="Reward digit for this challenge.")

    def clean(self):
        super().clean()
        if self.order == 2:
            answer = self.correct_answer.strip().lower()
            if len(answer) != 5 or not answer.isascii() or not answer.isalpha():
                raise ValidationError({"correct_answer": "Wordle requires exactly five letters (A-Z)."})
            self.correct_answer = answer

    class Meta:
        ordering = ["order"]

    def __str__(self) -> str:
        return f"{self.get_order_display()}: {self.question[:40]}"


class QuizQuestion(models.Model):
    order = models.PositiveSmallIntegerField(unique=True, validators=[MinValueValidator(1), MaxValueValidator(3)])
    question = models.TextField()
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    correct_option = models.CharField(max_length=1, choices=[("a", "A"), ("b", "B"), ("c", "C")])
    explanation = models.TextField(blank=True)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.order}. {self.question[:60]}"


class PlayerProgress(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    completed = models.JSONField(default=list, blank=True)
    wordle_guesses = models.JSONField(default=list, blank=True)
    wordle_word = models.CharField(max_length=5, blank=True)

    def __str__(self):
        return f"Progress for {self.user}"
