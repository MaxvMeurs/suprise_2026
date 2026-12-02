from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("sudoku/", views.sudoku, name="sudoku"),
    path("woordle/", views.wordle, name="wordle"),
    path("weetjes/", views.quiz, name="quiz"),
]
