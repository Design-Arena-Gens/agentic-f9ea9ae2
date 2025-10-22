from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import GlossaryTerm, Lesson, Exercise


class Command(BaseCommand):
    help = 'Populate database with sample Guarani learning data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample data...')
        
        User.objects.get_or_create(
            username='demo',
            defaults={'email': 'demo@example.com'}
        )
        
        glossary_terms = [
            {
                'guarani_word': "Mba'éichapa",
                'english_translation': 'How are you?',
                'spanish_translation': '¿Cómo estás?',
                'pronunciation': 'mbah-eh-ee-CHA-pah',
                'part_of_speech': 'phrase',
                'example_sentence': "Mba'éichapa che angirũ? - How are you, my friend?"
            },
            {
                'guarani_word': 'Aguyje',
                'english_translation': 'Thank you',
                'spanish_translation': 'Gracias',
                'pronunciation': 'ah-goo-YEH',
                'part_of_speech': 'interjection',
                'example_sentence': 'Aguyje nde pytyvõ rehe - Thank you for your help'
            },
            {
                'guarani_word': 'Che',
                'english_translation': 'I, me',
                'spanish_translation': 'Yo, me',
                'pronunciation': 'cheh',
                'part_of_speech': 'pronoun',
                'example_sentence': 'Che ahá - I go'
            },
            {
                'guarani_word': 'Nde',
                'english_translation': 'You',
                'spanish_translation': 'Tú',
                'pronunciation': 'ndeh',
                'part_of_speech': 'pronoun',
                'example_sentence': 'Nde rehó - You go'
            },
            {
                'guarani_word': 'Mitã',
                'english_translation': 'Child',
                'spanish_translation': 'Niño',
                'pronunciation': 'mee-TAH',
                'part_of_speech': 'noun',
                'example_sentence': "Mitã oñembosarái - The child plays"
            },
            {
                'guarani_word': 'Ñande',
                'english_translation': 'We (inclusive)',
                'spanish_translation': 'Nosotros (inclusivo)',
                'pronunciation': 'nyahn-DEH',
                'part_of_speech': 'pronoun',
                'example_sentence': 'Ñande roguata - We walk'
            },
            {
                'guarani_word': 'Kárai',
                'english_translation': 'Sir, mister',
                'spanish_translation': 'Señor',
                'pronunciation': 'KAH-rah-ee',
                'part_of_speech': 'noun',
                'example_sentence': 'Kárai oú - The man comes'
            },
            {
                'guarani_word': 'Kuña',
                'english_translation': 'Woman',
                'spanish_translation': 'Mujer',
                'pronunciation': 'koo-NYAH',
                'part_of_speech': 'noun',
                'example_sentence': 'Kuña omba\'apo - The woman works'
            },
        ]
        
        for term_data in glossary_terms:
            GlossaryTerm.objects.get_or_create(
                guarani_word=term_data['guarani_word'],
                defaults=term_data
            )
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(glossary_terms)} glossary terms'))
        
        lessons_data = [
            {
                'title': 'Introduction to Guarani',
                'description': 'Learn the basics of Guarani language and culture',
                'difficulty': 'beginner',
                'order': 1,
                'content': '''Welcome to Guarani! Guarani is an indigenous language spoken by millions in Paraguay, 
                Bolivia, Argentina, and Brazil. It is one of the official languages of Paraguay alongside Spanish.
                
                In this lesson, you will learn:
                - Basic greetings
                - Personal pronouns
                - Simple sentence structure
                
                Let\'s start with the most common greeting: Mba\'éichapa (How are you?)'''
            },
            {
                'title': 'Personal Pronouns',
                'description': 'Master the Guarani personal pronouns',
                'difficulty': 'beginner',
                'order': 2,
                'content': '''Guarani has a unique pronoun system. The most important pronouns are:
                
                - Che (I, me)
                - Nde (You - singular)
                - Ha\'e (He, she, it)
                - Ñande (We - inclusive, including the listener)
                - Ore (We - exclusive, not including the listener)
                - Peẽ (You - plural)
                - Ha\'ekuéra (They)
                
                The distinction between inclusive and exclusive "we" is important in Guarani!'''
            },
            {
                'title': 'Common Greetings',
                'description': 'Learn how to greet people in Guarani',
                'difficulty': 'beginner',
                'order': 3,
                'content': '''Here are the most common greetings in Guarani:
                
                - Mba\'éichapa - How are you?
                - Mba\'éichapa nde ko\'ẽ - Good morning (How is your dawn?)
                - Mba\'éichapa nde ka\'aru - Good afternoon
                - Mba\'éichapa nde pyhare - Good evening
                - Aguyje - Thank you
                - Jajoecha peve - See you later
                
                Practice these greetings daily!'''
            },
        ]
        
        for lesson_data in lessons_data:
            lesson, created = Lesson.objects.get_or_create(
                title=lesson_data['title'],
                defaults=lesson_data
            )
            
            if created and lesson.order == 1:
                exercises = [
                    {
                        'lesson': lesson,
                        'question_type': 'multiple_choice',
                        'question_text': 'What does "Mba\'éichapa" mean in English?',
                        'correct_answer': 'How are you?',
                        'options': ['Hello', 'How are you?', 'Goodbye', 'Thank you'],
                        'explanation': 'Mba\'éichapa is the most common way to ask "How are you?" in Guarani.',
                        'order': 1
                    },
                    {
                        'lesson': lesson,
                        'question_type': 'multiple_choice',
                        'question_text': 'How do you say "Thank you" in Guarani?',
                        'correct_answer': 'Aguyje',
                        'options': ['Mba\'éichapa', 'Aguyje', 'Che', 'Nde'],
                        'explanation': 'Aguyje means "Thank you" in Guarani.',
                        'order': 2
                    },
                    {
                        'lesson': lesson,
                        'question_type': 'fill_blank',
                        'question_text': 'Complete: ___ ahá (I go)',
                        'correct_answer': 'Che',
                        'options': [],
                        'explanation': 'Che is the pronoun for "I" or "me" in Guarani.',
                        'order': 3
                    },
                ]
                
                for exercise_data in exercises:
                    Exercise.objects.create(**exercise_data)
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons with exercises'))
        self.stdout.write(self.style.SUCCESS('Sample data population complete!'))
