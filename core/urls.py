from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    GlossaryTermViewSet, LessonViewSet, ExerciseViewSet,
    UserProgressViewSet, chat_with_ai, dashboard_stats
)

router = DefaultRouter()
router.register(r'glossary', GlossaryTermViewSet)
router.register(r'lessons', LessonViewSet)
router.register(r'exercises', ExerciseViewSet)
router.register(r'progress', UserProgressViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('chat/', chat_with_ai, name='chat'),
    path('dashboard/', dashboard_stats, name='dashboard'),
]
