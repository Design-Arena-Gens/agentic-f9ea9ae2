const API_BASE_URL = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:8000/api'
    : 'https://agentic-f9ea9ae2.vercel.app/api';
let currentUser = 1;

document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

function initializeApp() {
    setupNavigation();
    setupChatPanel();
    loadDashboard();
}

function setupNavigation() {
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const page = link.dataset.page;
            
            navLinks.forEach(l => {
                l.classList.remove('active');
                l.removeAttribute('aria-current');
            });
            link.classList.add('active');
            link.setAttribute('aria-current', 'page');
            
            document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
            document.getElementById(`${page}-page`).classList.add('active');
            
            document.getElementById('page-title').textContent = 
                page.charAt(0).toUpperCase() + page.slice(1);
            
            switch(page) {
                case 'dashboard':
                    loadDashboard();
                    break;
                case 'lessons':
                    loadLessons();
                    break;
                case 'glossary':
                    loadGlossary();
                    break;
                case 'exercises':
                    loadExercisesPage();
                    break;
            }
        });
    });
}

function setupChatPanel() {
    const chatToggle = document.querySelector('.chat-toggle');
    const chatClose = document.querySelector('.chat-close');
    const chatPanel = document.querySelector('.chat-panel');
    const chatForm = document.getElementById('chat-form');
    
    chatToggle.addEventListener('click', () => {
        chatPanel.classList.add('open');
    });
    
    chatClose.addEventListener('click', () => {
        chatPanel.classList.remove('open');
    });
    
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const input = document.getElementById('chat-input');
        const message = input.value.trim();
        
        if (!message) return;
        
        addChatMessage(message, 'user');
        input.value = '';
        
        try {
            const response = await fetch(`${API_BASE_URL}/chat/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: message,
                    session_id: 'web-session',
                    user_id: currentUser
                })
            });
            
            const data = await response.json();
            addChatMessage(data.response, 'bot');
        } catch (error) {
            console.error('Chat error:', error);
            addChatMessage('Sorry, I encountered an error. Please try again.', 'bot');
        }
    });
}

function addChatMessage(text, sender) {
    const messagesContainer = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${sender}`;
    messageDiv.innerHTML = `<p>${text}</p>`;
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

async function loadDashboard() {
    try {
        const response = await fetch(`${API_BASE_URL}/dashboard/?user_id=${currentUser}`);
        const data = await response.json();
        
        document.getElementById('total-lessons').textContent = data.total_lessons;
        document.getElementById('completed-lessons').textContent = data.completed_lessons;
        document.getElementById('total-terms').textContent = data.total_terms;
        document.getElementById('completion-percentage').textContent = 
            `${Math.round(data.completion_percentage)}%`;
        
        const activityContainer = document.getElementById('recent-activity');
        if (data.recent_progress && data.recent_progress.length > 0) {
            activityContainer.innerHTML = data.recent_progress.map(item => `
                <div class="activity-item">
                    <strong>${item.lesson_title}</strong>
                    <p>Score: ${item.score}% - ${item.completed ? 'Completed' : 'In Progress'}</p>
                </div>
            `).join('');
        } else {
            activityContainer.innerHTML = '<p class="info-message">No recent activity. Start learning!</p>';
        }
    } catch (error) {
        console.error('Dashboard error:', error);
        document.getElementById('recent-activity').innerHTML = 
            '<p class="info-message">Unable to load dashboard data</p>';
    }
}

async function loadLessons(difficulty = '') {
    try {
        const url = difficulty ? 
            `${API_BASE_URL}/lessons/?difficulty=${difficulty}` : 
            `${API_BASE_URL}/lessons/`;
        
        const response = await fetch(url);
        const lessons = await response.json();
        
        const lessonsContainer = document.getElementById('lessons-list');
        
        if (lessons.length === 0) {
            lessonsContainer.innerHTML = '<p class="info-message">No lessons available</p>';
            return;
        }
        
        lessonsContainer.innerHTML = lessons.map(lesson => `
            <div class="lesson-card">
                <span class="difficulty-badge ${lesson.difficulty}">${lesson.difficulty}</span>
                <h4>${lesson.title}</h4>
                <p>${lesson.description}</p>
                <button class="btn btn-primary" onclick="viewLesson(${lesson.id})">
                    Start Lesson
                </button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Lessons error:', error);
        document.getElementById('lessons-list').innerHTML = 
            '<p class="info-message">Unable to load lessons</p>';
    }
}

const difficultyFilter = document.getElementById('difficulty-filter');
if (difficultyFilter) {
    difficultyFilter.addEventListener('change', (e) => {
        loadLessons(e.target.value);
    });
}

async function viewLesson(lessonId) {
    try {
        const response = await fetch(`${API_BASE_URL}/lessons/${lessonId}/`);
        const lesson = await response.json();
        
        alert(`Lesson: ${lesson.title}\n\n${lesson.content}\n\nClick OK to continue to exercises.`);
        
        document.querySelector('[data-page="exercises"]').click();
        document.getElementById('lesson-filter').value = lessonId;
        loadExercises(lessonId);
    } catch (error) {
        console.error('View lesson error:', error);
    }
}

async function loadGlossary(search = '') {
    try {
        const url = search ? 
            `${API_BASE_URL}/glossary/?search=${encodeURIComponent(search)}` : 
            `${API_BASE_URL}/glossary/`;
        
        const response = await fetch(url);
        const terms = await response.json();
        
        const glossaryContainer = document.getElementById('glossary-list');
        
        if (terms.length === 0) {
            glossaryContainer.innerHTML = '<p class="info-message">No terms found</p>';
            return;
        }
        
        glossaryContainer.innerHTML = terms.map(term => `
            <div class="glossary-card">
                <h4>${term.guarani_word}</h4>
                <p><strong>English:</strong> ${term.english_translation}</p>
                ${term.spanish_translation ? `<p><strong>Spanish:</strong> ${term.spanish_translation}</p>` : ''}
                ${term.pronunciation ? `<p><strong>Pronunciation:</strong> ${term.pronunciation}</p>` : ''}
                ${term.part_of_speech ? `<p><strong>Type:</strong> ${term.part_of_speech}</p>` : ''}
                ${term.example_sentence ? `<p><em>${term.example_sentence}</em></p>` : ''}
            </div>
        `).join('');
    } catch (error) {
        console.error('Glossary error:', error);
        document.getElementById('glossary-list').innerHTML = 
            '<p class="info-message">Unable to load glossary</p>';
    }
}

const glossarySearch = document.getElementById('glossary-search');
if (glossarySearch) {
    let searchTimeout;
    glossarySearch.addEventListener('input', (e) => {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(() => {
            loadGlossary(e.target.value);
        }, 300);
    });
}

async function loadExercisesPage() {
    try {
        const response = await fetch(`${API_BASE_URL}/lessons/`);
        const lessons = await response.json();
        
        const lessonFilter = document.getElementById('lesson-filter');
        lessonFilter.innerHTML = '<option value="">Choose a lesson</option>' +
            lessons.map(lesson => `
                <option value="${lesson.id}">${lesson.title}</option>
            `).join('');
        
        lessonFilter.addEventListener('change', (e) => {
            if (e.target.value) {
                loadExercises(e.target.value);
            } else {
                document.getElementById('exercises-container').innerHTML = 
                    '<p class="info-message">Select a lesson to view exercises</p>';
            }
        });
    } catch (error) {
        console.error('Load exercises page error:', error);
    }
}

async function loadExercises(lessonId) {
    try {
        const response = await fetch(`${API_BASE_URL}/lessons/${lessonId}/exercises/`);
        const exercises = await response.json();
        
        const container = document.getElementById('exercises-container');
        
        if (exercises.length === 0) {
            container.innerHTML = '<p class="info-message">No exercises available for this lesson</p>';
            return;
        }
        
        container.innerHTML = exercises.map((exercise, index) => {
            if (exercise.question_type === 'multiple_choice') {
                return `
                    <div class="exercise-card" data-exercise-id="${exercise.id}">
                        <h4>Question ${index + 1}</h4>
                        <p class="question-text">${exercise.question_text}</p>
                        <ul class="options-list">
                            ${exercise.options.map(option => `
                                <li>
                                    <button class="option-btn" onclick="checkAnswer(${exercise.id}, '${option}')">
                                        ${option}
                                    </button>
                                </li>
                            `).join('')}
                        </ul>
                        <div id="feedback-${exercise.id}"></div>
                    </div>
                `;
            } else if (exercise.question_type === 'fill_blank') {
                return `
                    <div class="exercise-card" data-exercise-id="${exercise.id}">
                        <h4>Question ${index + 1}</h4>
                        <p class="question-text">${exercise.question_text}</p>
                        <input type="text" class="answer-input" id="answer-${exercise.id}" 
                               placeholder="Type your answer...">
                        <button class="btn btn-primary" 
                                onclick="checkFillBlank(${exercise.id})">
                            Submit Answer
                        </button>
                        <div id="feedback-${exercise.id}"></div>
                    </div>
                `;
            }
            return '';
        }).join('');
    } catch (error) {
        console.error('Load exercises error:', error);
        document.getElementById('exercises-container').innerHTML = 
            '<p class="info-message">Unable to load exercises</p>';
    }
}

async function checkAnswer(exerciseId, answer) {
    try {
        const response = await fetch(`${API_BASE_URL}/exercises/${exerciseId}/check_answer/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ answer: answer })
        });
        
        const result = await response.json();
        const feedbackDiv = document.getElementById(`feedback-${exerciseId}`);
        
        if (result.correct) {
            feedbackDiv.innerHTML = `
                <div class="feedback correct">
                    <strong>Correct!</strong> ${result.explanation || ''}
                </div>
            `;
        } else {
            feedbackDiv.innerHTML = `
                <div class="feedback incorrect">
                    <strong>Incorrect.</strong> The correct answer is: ${result.correct_answer}
                    ${result.explanation ? `<br>${result.explanation}` : ''}
                </div>
            `;
        }
        
        const card = document.querySelector(`[data-exercise-id="${exerciseId}"]`);
        card.querySelectorAll('.option-btn').forEach(btn => {
            btn.disabled = true;
            if (btn.textContent.trim() === result.correct_answer) {
                btn.classList.add('correct');
            } else if (btn.textContent.trim() === answer && !result.correct) {
                btn.classList.add('incorrect');
            }
        });
    } catch (error) {
        console.error('Check answer error:', error);
    }
}

async function checkFillBlank(exerciseId) {
    const answerInput = document.getElementById(`answer-${exerciseId}`);
    const answer = answerInput.value.trim();
    
    if (!answer) {
        alert('Please enter an answer');
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/exercises/${exerciseId}/check_answer/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ answer: answer })
        });
        
        const result = await response.json();
        const feedbackDiv = document.getElementById(`feedback-${exerciseId}`);
        
        if (result.correct) {
            feedbackDiv.innerHTML = `
                <div class="feedback correct">
                    <strong>Correct!</strong> ${result.explanation || ''}
                </div>
            `;
            answerInput.disabled = true;
        } else {
            feedbackDiv.innerHTML = `
                <div class="feedback incorrect">
                    <strong>Incorrect.</strong> The correct answer is: ${result.correct_answer}
                    ${result.explanation ? `<br>${result.explanation}` : ''}
                </div>
            `;
        }
    } catch (error) {
        console.error('Check answer error:', error);
    }
}
