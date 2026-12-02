from django.core.management.base import BaseCommand
from poemlock.models import Poem, Task, QuizQuestion

class Command(BaseCommand):
    help = "Seed database with initial data"

    def handle(self, *args, **options):
        # 1. Active poem
        Poem.objects.update_or_create(
            active=True,
            defaults={"title": "Jouw Gedicht", "body": "Hier komt straks jouw gedicht."}
        )

        # 2. Tasks
        Task.objects.update_or_create(
            order=1,
            defaults={"question": "Los de Sudoku op om het eerste cijfer te vinden.", "digit": "3"}
        )
        Task.objects.update_or_create(
            order=2,
            defaults={
                "question": "Raad het woord van vijf letters (Wordle).",
                "correct_answer": "pakje",
                "digit": "7"
            }
        )
        Task.objects.update_or_create(
            order=3,
            defaults={"question": "Beantwoord de weetjes over Sinterklaas.", "digit": "4"}
        )

        # 3. Quiz Questions
        QuizQuestion.objects.update_or_create(
            order=1,
            defaults={
                "question": "Hoe heet het paard van Sinterklaas?",
                "option_a": "Slecht-weer-vandaag",
                "option_b": "Amerigo",
                "option_c": "Ozosnel",
                "correct_option": "c",
                "explanation": "Tegenwoordig heet het paard Ozosnel."
            }
        )
        QuizQuestion.objects.update_or_create(
            order=2,
            defaults={
                "question": "Waar komt Sinterklaas vandaan?",
                "option_a": "Duitsland",
                "option_b": "Spanje",
                "option_c": "Turkije",
                "correct_option": "b",
                "explanation": "Sinterklaas komt elk jaar met de stoomboot uit Spanje."
            }
        )
        QuizQuestion.objects.update_or_create(
            order=3,
            defaults={
                "question": "Wat strooien de Pieten?",
                "option_a": "Pepernoten",
                "option_b": "Confetti",
                "option_c": "Zand",
                "correct_option": "a",
                "explanation": "De Pieten strooien met pepernoten en ander snoepgoed."
            }
        )

        self.stdout.write(self.style.SUCCESS("Database succesvol gevuld met startdata!"))
