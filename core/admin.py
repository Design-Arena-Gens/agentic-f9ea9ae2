from django.contrib import admin
from .models import GlossaryTerm, Lesson, Exercise, UserProgress, ChatMessage


@admin.register(GlossaryTerm)
class GlossaryTermAdmin(admin.ModelAdmin):
    list_display = ['guarani_word', 'english_translation', 'part_of_speech', 'created_at']
    search_fields = ['guarani_word', 'english_translation', 'spanish_translation']
    list_filter = ['part_of_speech', 'created_at']


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'difficulty', 'order', 'created_at']
    search_fields = ['title', 'description']
    list_filter = ['difficulty', 'created_at']
    ordering = ['order']


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['lesson', 'question_type', 'order', 'created_at']
    search_fields = ['question_text', 'correct_answer']
    list_filter = ['question_type', 'lesson', 'created_at']
    ordering = ['lesson', 'order']


@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'lesson', 'completed', 'score', 'updated_at']
    search_fields = ['user__username', 'lesson__title']
    list_filter = ['completed', 'updated_at']


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'user', 'created_at']
    search_fields = ['message', 'response', 'session_id']
    list_filter = ['created_at']
