from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .games import valid_sudoku, wordle_feedback
from .models import PlayerProgress, Task, Poem, QuizQuestion

class GameLogicTest(TestCase):
    def test_valid_sudoku(self):
        # Test invalid cases
        self.assertFalse(valid_sudoku(["1"] * 81))
        self.assertFalse(valid_sudoku(["0"] * 81))
        self.assertFalse(valid_sudoku([""] * 81))

    def test_wordle_feedback(self):
        # Test exact match
        self.assertEqual(wordle_feedback("pakje", "pakje"), ["correct"] * 5)
        # Test absent
        self.assertEqual(wordle_feedback("xxxxx", "abcde"), ["absent"] * 5)
        # Test present
        self.assertEqual(wordle_feedback("abcde", "eabcd"), ["present"] * 5)
        # Test double letters
        self.assertEqual(wordle_feedback("lopen", "lepel"), ["correct", "absent", "correct", "correct", "absent"])
        self.assertEqual(wordle_feedback("geese", "chess"), ["absent", "absent", "correct", "correct", "absent"])

class ViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="password")
        self.client = Client()
        self.poem = Poem.objects.create(title="Test", body="Test body", active=True)
        self.task1 = Task.objects.create(order=1, question="Sudoku", digit="3")
        self.task2 = Task.objects.create(order=2, question="Wordle", correct_answer="pakje", digit="7")
        self.task3 = Task.objects.create(order=3, question="Quiz", digit="4")

    def test_home_requires_login(self):
        response = self.client.get(reverse("home"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('home')}")

    def test_quiz_completion(self):
        self.client.login(username="testuser", password="password")
        q1 = QuizQuestion.objects.create(order=1, question="Q1", option_a="A", option_b="B", option_c="C", correct_option="a")
        q2 = QuizQuestion.objects.create(order=2, question="Q2", option_a="A", option_b="B", option_c="C", correct_option="b")
        q3 = QuizQuestion.objects.create(order=3, question="Q3", option_a="A", option_b="B", option_c="C", correct_option="c")
        
        post_data = {
            f"question_{q1.pk}": "a",
            f"question_{q2.pk}": "b",
            f"question_{q3.pk}": "c",
        }
        response = self.client.post(reverse("quiz"), post_data, follow=True)
        self.assertRedirects(response, reverse("home"))
        
        progress = PlayerProgress.objects.get(user=self.user)
        self.assertIn(3, progress.completed)
        
        # Check if success message is present in Dutch
        messages = list(response.context['messages'])
        self.assertEqual(len(messages), 1)
        self.assertIn("Goed gedaan!", str(messages[0]))
        self.assertIn("4", str(messages[0]))
