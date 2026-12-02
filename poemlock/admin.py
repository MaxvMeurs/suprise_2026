from django.contrib import admin
from .models import PlayerProgress, Poem, QuizQuestion, Task


@admin.register(Poem)
class PoemAdmin(admin.ModelAdmin):
    list_display = ("title", "active", "created_at")
    list_filter = ("active", "created_at")
    search_fields = ("title", "body")
    ordering = ("-created_at",)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("order", "question", "digit")
    list_editable = ("digit",)
    ordering = ("order",)
    search_fields = ("question",)


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("order", "question", "correct_option")
    ordering = ("order",)


@admin.register(PlayerProgress)
class PlayerProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "completed", "wordle_word")
    readonly_fields = ("completed", "wordle_guesses")
