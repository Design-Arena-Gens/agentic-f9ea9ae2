# Guarani Language Learning Application

A comprehensive web application for learning the Guarani language, featuring a Django REST API backend and a responsive frontend with modern UI/UX design.

## Features

### Backend (Django REST API)
- **Glossary Management**: CRUD operations for Guarani vocabulary terms with search and filtering
- **Lesson System**: Structured lessons with difficulty levels (beginner, intermediate, advanced)
- **Exercise System**: Multiple question types including:
  - Multiple choice questions
  - Fill-in-the-blank exercises
  - Translation exercises
  - Matching exercises
- **Progress Tracking**: User progress monitoring with scores and completion status
- **AI Teacher Chatbot**: Conversational AI support for language practice
- **Multimedia Support**: Audio and image file support for lessons and exercises

### Frontend
- **Responsive Design**: Optimized for desktop and mobile devices
- **Accessibility**: WCAG 2.1 AA compliant with ARIA attributes and keyboard navigation
- **Color Scheme**: Calming green (#4CAF50, #81C784) and blue (#2196F3, #64B5F6) palette
- **Dashboard**: Learning progress overview with statistics
- **Interactive Lessons**: Browse and complete lessons by difficulty
- **Searchable Glossary**: Quick access to vocabulary with real-time search
- **Exercise Practice**: Interactive exercises with immediate feedback
- **AI Chat Panel**: Always-accessible AI teacher for questions and practice

## Technology Stack

### Backend
- Django 5.2.7
- Django REST Framework 3.16.1
- Django CORS Headers 4.9.0
- SQLite (development database)
- Pillow (image processing)

### Frontend
- HTML5
- CSS3 (with CSS Grid and Flexbox)
- Vanilla JavaScript (ES6+)
- No framework dependencies for maximum compatibility

## Installation & Setup

### Prerequisites
- Python 3.12+
- pip
- Virtual environment (recommended)

### Backend Setup

1. Clone the repository:
```bash
git clone https://github.com/Design-Arena-Gens/agentic-f9ea9ae2.git
cd agentic-f9ea9ae2
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install django djangorestframework django-cors-headers pillow
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Populate sample data:
```bash
python manage.py populate_data
```

6. Create superuser (optional):
```bash
python manage.py createsuperuser
```

7. Start development server:
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

### Frontend Access

The frontend is deployed at: **https://agentic-f9ea9ae2.vercel.app**

For local development, open `frontend/index.html` in a web browser or serve it with a local server.

## API Endpoints

### Glossary
- `GET /api/glossary/` - List all terms
- `GET /api/glossary/?search=word` - Search terms
- `GET /api/glossary/{id}/` - Get specific term
- `POST /api/glossary/` - Create new term
- `PUT /api/glossary/{id}/` - Update term
- `DELETE /api/glossary/{id}/` - Delete term

### Lessons
- `GET /api/lessons/` - List all lessons
- `GET /api/lessons/?difficulty=beginner` - Filter by difficulty
- `GET /api/lessons/{id}/` - Get specific lesson
- `GET /api/lessons/{id}/exercises/` - Get lesson exercises

### Exercises
- `GET /api/exercises/` - List all exercises
- `POST /api/exercises/{id}/check_answer/` - Check answer

### Progress
- `GET /api/progress/?user_id=1` - Get user progress
- `GET /api/progress/stats/?user_id=1` - Get user statistics

### Dashboard
- `GET /api/dashboard/?user_id=1` - Get dashboard data

### Chat
- `POST /api/chat/` - Send message to AI teacher

## Design Principles

### Color Palette
- Primary Green: #4CAF50
- Light Green: #81C784
- Primary Blue: #2196F3
- Light Blue: #64B5F6
- Background: #f5f5f5
- Card Background: #ffffff

### Spacing
- 8px grid system for consistent spacing
- Responsive breakpoints at 768px for mobile

### Accessibility
- Semantic HTML elements
- ARIA labels and roles
- Keyboard navigation support
- Sufficient color contrast ratios
- Focus indicators on interactive elements
- Screen reader compatible

## Sample Data

The application comes with pre-populated sample data including:
- 8 Guarani vocabulary terms
- 3 beginner lessons
- Multiple practice exercises
- Example sentences and pronunciations

## Development Notes

### Backend
- The backend uses SQLite for development (data persists in `db.sqlite3`)
- CORS is enabled for all origins in development
- Media files are stored in the `media/` directory
- Static files are collected in `staticfiles/`

### Frontend
- The frontend automatically detects if running locally or in production
- Local development uses `http://localhost:8000/api`
- Production uses the deployed API endpoint
- All API calls include error handling

## Deployment

### Frontend (Vercel)
The frontend is deployed to Vercel at: https://agentic-f9ea9ae2.vercel.app

To redeploy:
```bash
cd frontend
vercel deploy --prod --yes --token $VERCEL_TOKEN
```

### Backend
The Django backend can be deployed to various platforms:
- Heroku
- Railway
- PythonAnywhere
- AWS/GCP/Azure

Note: Update the `API_BASE_URL` in `frontend/app.js` to point to your deployed backend.

## Future Enhancements

- User authentication and registration
- Audio pronunciation for all terms
- Speech recognition for pronunciation practice
- Advanced AI chatbot with GPT integration
- Lesson completion certificates
- Social features (leaderboards, sharing)
- Mobile app versions
- Offline mode support

## Contributing

This project was created as part of a language learning initiative. Contributions are welcome!

## License

This project is open source and available under the MIT License.

## Credits

Developed by Devin for Design Arena Founders
- GitHub: @grxxce
- Email: founders@designarena.ai
- Devin Run: https://app.devin.ai/sessions/9a4e12ee9ab748b0bafb1b6abadb806e
