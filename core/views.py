from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.db.models import Q, Avg
from .models import GlossaryTerm, Lesson, Exercise, UserProgress, ChatMessage
from .serializers import (
    GlossaryTermSerializer, LessonSerializer, ExerciseSerializer,
    UserProgressSerializer, ChatMessageSerializer
)
import random


class GlossaryTermViewSet(viewsets.ModelViewSet):
    queryset = GlossaryTerm.objects.all()
    serializer_class = GlossaryTermSerializer
    
    def get_queryset(self):
        queryset = GlossaryTerm.objects.all()
        search = self.request.query_params.get('search', None)
        part_of_speech = self.request.query_params.get('part_of_speech', None)
        
        if search:
            queryset = queryset.filter(
                Q(guarani_word__icontains=search) |
                Q(english_translation__icontains=search) |
                Q(spanish_translation__icontains=search)
            )
        
        if part_of_speech:
            queryset = queryset.filter(part_of_speech=part_of_speech)
        
        return queryset


class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    
    def get_queryset(self):
        queryset = Lesson.objects.all()
        difficulty = self.request.query_params.get('difficulty', None)
        
        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
        
        return queryset
    
    @action(detail=True, methods=['get'])
    def exercises(self, request, pk=None):
        lesson = self.get_object()
        exercises = lesson.exercises.all()
        serializer = ExerciseSerializer(exercises, many=True)
        return Response(serializer.data)


class ExerciseViewSet(viewsets.ModelViewSet):
    queryset = Exercise.objects.all()
    serializer_class = ExerciseSerializer
    
    @action(detail=True, methods=['post'])
    def check_answer(self, request, pk=None):
        exercise = self.get_object()
        user_answer = request.data.get('answer', '')
        
        is_correct = user_answer.strip().lower() == exercise.correct_answer.strip().lower()
        
        return Response({
            'correct': is_correct,
            'correct_answer': exercise.correct_answer,
            'explanation': exercise.explanation
        })


class UserProgressViewSet(viewsets.ModelViewSet):
    queryset = UserProgress.objects.all()
    serializer_class = UserProgressSerializer
    
    def get_queryset(self):
        queryset = UserProgress.objects.all()
        user_id = self.request.query_params.get('user_id', None)
        
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        user_id = request.query_params.get('user_id')
        if not user_id:
            return Response({'error': 'user_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        progress = UserProgress.objects.filter(user_id=user_id)
        total_lessons = Lesson.objects.count()
        completed_lessons = progress.filter(completed=True).count()
        avg_score = progress.aggregate(Avg('score'))['score__avg'] or 0
        
        return Response({
            'total_lessons': total_lessons,
            'completed_lessons': completed_lessons,
            'completion_percentage': (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0,
            'average_score': round(avg_score, 2)
        })


@api_view(['POST'])
def chat_with_ai(request):
    message = request.data.get('message', '')
    session_id = request.data.get('session_id', 'default')
    user_id = request.data.get('user_id')
    
    responses = [
        "Mba'éichapa! That's a great question about Guarani. Let me help you with that.",
        "In Guarani, we express that concept differently. Let me explain...",
        "Excellent! You're making great progress in learning Guarani.",
        "That's a common question for Guarani learners. Here's what you need to know...",
        "Guarani is a beautiful language! Let's practice that phrase together.",
        "Good effort! In Guarani, the word order is slightly different. Try this...",
        "Mba'éichapa means 'How are you?' in Guarani. It's one of the most common greetings!",
        "The pronunciation in Guarani can be tricky. Let's break it down syllable by syllable.",
        "That's correct! You're really getting the hang of Guarani grammar.",
        "In Guarani culture, that expression has special significance. Let me tell you more..."
    ]
    
    ai_response = random.choice(responses)
    
    chat_message = ChatMessage.objects.create(
        user_id=user_id if user_id else None,
        session_id=session_id,
        message=message,
        response=ai_response
    )
    
    serializer = ChatMessageSerializer(chat_message)
    return Response(serializer.data)


@api_view(['GET'])
def dashboard_stats(request):
    user_id = request.query_params.get('user_id', 1)
    
    total_lessons = Lesson.objects.count()
    total_terms = GlossaryTerm.objects.count()
    
    user_progress = UserProgress.objects.filter(user_id=user_id)
    completed_lessons = user_progress.filter(completed=True).count()
    
    recent_progress = user_progress.order_by('-updated_at')[:5]
    recent_serializer = UserProgressSerializer(recent_progress, many=True)
    
    return Response({
        'total_lessons': total_lessons,
        'completed_lessons': completed_lessons,
        'total_terms': total_terms,
        'completion_percentage': (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0,
        'recent_progress': recent_serializer.data
    })
