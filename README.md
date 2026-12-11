# LivingBooks AI – Intelligent eBook Learning and Personal Knowledge Platform

![LivingBooks AI](https://img.shields.io/badge/LivingBooks_AI-Intelligent_eBook_Platform-2563eb?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React_18-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Python 3.11](https://img.shields.io/badge/Python_3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)

**LivingBooks AI** is a modern, full-stack, AI-powered reading and knowledge mastery web application that transforms standard PDF books into interactive, grounded learning experiences.

Users can upload their books, read them online with an integrated PDF reader, understand difficult concepts, generate structured summaries, chat conversationally with their books using Retrieval-Augmented Generation (RAG), test their comprehension with auto-generated quizzes, practice active recall with spaced-repetition flashcards, organize bookmarks and personal notes, and track their reading habits through visual analytics.

---

## Architecture & Technology Stack

```
LivingBooks AI
      │
      ▼
React 18 + Vite Frontend (Port 5173)
  ├── Custom CSS Design System (Light, Sepia, Dark Themes)
  ├── React Router v6 SPA Routing & Auth Guards
  ├── Axios API Client with JWT Interceptors
  ├── PDF.js Canvas-Based Document Rendering
  ├── Recharts Visual Analytics
  └── Lucide React Icon System
      │
      ▼ REST API (/api)
Python FastAPI Backend (Port 8000)
  ├── Uvicorn ASGI Server
  ├── JWT Authentication & bcrypt Password Hashing
  ├── PyMuPDF (fitz) Document Extraction & Chunking
  ├── AI Service Layer (Grounded RAG with Gemini API + Pure-Python TF-IDF Fallback)
  ├── Quiz Generation & Auto-Scoring Engine
  ├── Spaced-Repetition Flashcard Logic
  └── SQLAlchemy 2.0 ORM with Pydantic v2 Validation
      │
      ▼
MySQL Relational Database (with Automatic SQLite Development Fallback)
  ├── Users & User Preferences
  ├── Books & Extracted Document Chunks
  ├── Reading Progress & Reading Sessions
  ├── Bookmarks & Highlight Notes
  ├── AI Summaries & Book Chat Conversations
  └── Quizzes, Quiz Questions, Attempts & Flashcards
```

### Mandatory Stack Compliance
- **Frontend**: React 18, Vite, JavaScript, HTML5, Custom CSS (**Strictly No Tailwind CSS**), React Router, Axios, Lucide React, Recharts, PDF.js (`pdfjs-dist`).
- **Backend**: Python 3.11, FastAPI, Uvicorn, SQLAlchemy 2.0, Pydantic v2, PyMySQL, PyMuPDF, JWT & bcrypt.
- **Database**: MySQL persistent storage (with automatic database creation `livingbooks_ai` and development fallback to SQLite if local MySQL root password is unconfigured).
- **AI / ML**: Configurable Gemini API integration (`GEMINI_API_KEY`) with transparent offline extractive TF-IDF retrieval (no fabricated responses).

---

## Core Features

1. **Personal Digital Book Library**
   - Upload PDF eBooks (up to 50MB) with progress tracking.
   - Automatic cover image generation and total page count extraction.
   - Search by title/author, filter by reading status (`not_started`, `reading`, `completed`), sort by upload date or last opened.
   - Favorite books, edit metadata, and delete books with cascade cleanup.

2. **Interactive PDF Reader**
   - Canvas-based PDF viewer with zoom controls (50% to 200%), page navigation, and responsive layout.
   - In-reader full-text document search with highlighted jump-to-page results.
   - In-reader concept explanation modal for highlighted passages.
   - Quick one-click bookmarking and color-coded note creation from selected text.
   - Real-time reading session tracking (time spent and pages read).

3. **"Ask Your Book" – Grounded Conversational Q&A**
   - Multi-turn conversation interface with book context.
   - Retrieval-Augmented Generation (RAG): queries retrieve the most relevant text chunks from the book.
   - Factual responses include source page numbers for verification.
   - Honest fallback when offline: presents grounded excerpts with citations.

4. **AI-Powered Concept Simplifier**
   - Highlight any complex term or sentence while reading.
   - 5 explanation styles: *Simple (ELI5)*, *Detailed*, *Real-World Example*, *Step-by-Step*, or *Bullet Points*.
   - Save explanations directly as personal study notes or flashcards.

5. **AI Summarizer**
   - Generate summaries by *Full Book*, *Specific Chapter/Page Range*, *Key Takeaways*, or *Bullet Points*.
   - Add custom instructions to tailor focus for exam preparation or quick review.
   - Persistent summary archive linked to your library books.

6. **Quiz Generator & Auto-Scoring**
   - Generate custom multiple-choice quizzes with adjustable difficulty (*Easy*, *Medium*, *Hard*) and question counts (3–15).
   - Public endpoints mask correct answers to prevent client-side inspection.
   - Interactive quiz-taking UI with progress bar, question timer, and instant review mode showing explanations and source pages.
   - Comprehensive attempt history and score tracking.

7. **Spaced Repetition Flashcards**
   - Auto-generate flashcard decks from books or create custom flashcards manually.
   - 3D card flip animation for active recall.
   - Track mastery status: `New`, `Known`, or `Needs Revision`.
   - Study mode with random shuffle and revision filters.

8. **Personal Knowledge Management (PKM)**
   - Color-coded notes (Yellow, Blue, Green, Purple, Red) with markdown support.
   - Page bookmarks with direct "Open in Reader" links.
   - Global search querying across books, notes, summaries, flashcards, and bookmarks simultaneously.

9. **Reading Analytics & Dashboard**
   - Total reading time, pages completed, current streak, and books finished.
   - Category distribution pie chart and daily reading activity bar chart.
   - Continue reading cards with progress bars and quick-resume shortcuts.
   - Intelligent content-based book recommendations based on reading history.

10. **Reader Customization & Settings**
    - Reader themes: *Light (Modern)*, *Sepia (Warm Paper)*, and *Dark (Night)*.
    - Reader font size adjustments: *Small*, *Medium*, *Large*.
    - Profile management and secure password change.

---

## Getting Started in VS Code on Windows

### Prerequisites
1. **Python 3.11+** installed on Windows.
2. **Node.js (v18+)** installed on Windows.
3. **MySQL Server 8.0+** (running on port 3306), or use the automatic SQLite fallback.

---

### Step 1: Open the Project in VS Code
Open Visual Studio Code in the project directory:
```powershell
cd c:\Users\gonap\Projects\LivingBooksAI
code .
```

---

### Step 2: Backend Setup (FastAPI & Python)

1. Open a **PowerShell** terminal in VS Code:
```powershell
cd backend
```

2. Create and activate a Python virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
*(If PowerShell restricts script execution, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` or directly invoke `.\venv\Scripts\python.exe`)*

3. Install backend dependencies:
```powershell
pip install -r requirements.txt
```

4. Configure environment variables:
Copy `.env.example` to `.env` (or edit `backend/.env`):
```ini
# Security
SECRET_KEY=livingbooks-ai-secret-key-production-replace-in-env-32-chars-min
ACCESS_TOKEN_EXPIRE_MINUTES=10080

# Database Configuration (MySQL)
DB_TYPE=mysql
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password_here
MYSQL_DATABASE=livingbooks_ai

# Optional AI Key (Google Gemini)
GEMINI_API_KEY=your_gemini_api_key_here
AI_MODEL=gemini-1.5-flash
AI_PROVIDER=gemini
```
> **Note on MySQL**: If `MYSQL_PASSWORD` is left empty or MySQL is unavailable, the application automatically logs a notice and uses the SQLite fallback (`livingbooks_ai.db`) so the application remains runnable without crashing.

5. Seed demo data (creates demo user, sample eBook, quizzes, flashcards, notes):
```powershell
python seed_demo.py
```

6. Run backend test suite to verify:
```powershell
pytest -v
```

7. Start the FastAPI backend server:
```powershell
python run.py
```
*The backend API will be live at: **`http://localhost:8000`***
*Interactive Swagger API documentation: **`http://localhost:8000/docs`***

---

### Step 3: Frontend Setup (React & Vite)

1. Open a **second PowerShell terminal** in VS Code:
```powershell
cd frontend
```

2. Install dependencies using `npm.cmd`:
```powershell
npm.cmd install
```

3. Start the Vite development server:
```powershell
npm.cmd run dev
```
*The web application will open at: **`http://localhost:5173`***

---

## Pre-Configured Demo Credentials

To explore the platform with pre-populated books, reading progress, quizzes, notes, and flashcards:

- **Email**: `demo@livingbooks.ai`
- **Password**: `Password123!`

Alternatively, click **"Register"** on the landing page to create a personal account.

---

## Directory Structure

```text
LivingBooksAI/
├── README.md                      # Complete Project Documentation
├── backend/                       # Python FastAPI Backend
│   ├── run.py                     # Backend server entrypoint
│   ├── requirements.txt           # Pinned Python dependencies
│   ├── .env                       # Environment configuration
│   ├── .env.example               # Example environment variables
│   ├── create_sample_pdf.py       # Script to generate sample eBook PDF
│   ├── seed_demo.py               # Complete database and sample demo seeder
│   ├── app/
│   │   ├── main.py                # FastAPI app initialization, middleware, routes
│   │   ├── core/
│   │   │   ├── config.py          # Pydantic v2 application settings
│   │   │   └── security.py        # bcrypt password hashing & JWT handling
│   │   ├── database/
│   │   │   ├── base.py            # SQLAlchemy DeclarativeBase
│   │   │   └── connection.py      # MySQL engine & SQLite fallback resilience
│   │   ├── models/                # SQLAlchemy relational models
│   │   │   ├── user.py            # User authentication model
│   │   │   ├── book.py            # Book and DocumentChunk models
│   │   │   ├── reader.py          # ReadingProgress, ReadingSession, Bookmark, Note
│   │   │   └── learning.py        # Summary, Conversation, Quiz, Flashcard, Settings
│   │   ├── schemas/               # Pydantic validation & response schemas
│   │   ├── services/              # Business logic & AI algorithms
│   │   │   ├── auth_service.py    # Registration, login, profile security
│   │   │   ├── book_service.py    # File upload validation, metadata, CRUD
│   │   │   ├── pdf_service.py     # PyMuPDF text chunking & cover rendering
│   │   │   ├── ai_service.py      # TF-IDF retrieval & Gemini API client
│   │   │   ├── book_chat_service.py # RAG grounded multi-turn chat
│   │   │   ├── summary_service.py # Book & chapter summarization
│   │   │   ├── quiz_service.py    # Quiz generation & scoring
│   │   │   ├── flashcard_service.py # Flashcards & SRS status tracking
│   │   │   ├── notes_service.py   # PKM notes management
│   │   │   └── analytics_service.py # Aggregated reading metrics & recommendations
│   │   └── api/
│   │       ├── deps.py            # JWT token validation & user authorization
│   │       └── routes/            # REST API route controllers
│   └── tests/                     # Pytest automated test suite
│       ├── test_auth.py           # Registration & login tests
│       └── test_books_and_features.py # Book upload, reader, notes, and quiz tests
└── frontend/                      # React 18 + Vite Frontend
    ├── vite.config.js             # Vite proxy (/api -> http://localhost:8000)
    ├── package.json               # Frontend dependencies & scripts
    └── src/
        ├── App.jsx                # Route declarations & Context providers
        ├── main.jsx               # Application entrypoint
        ├── styles/
        │   ├── variables.css      # CSS theme tokens & variables
        │   └── index.css          # Design system & component CSS
        ├── services/
        │   └── api.js             # Axios client with JWT interceptors
        ├── context/
        │   ├── AuthContext.jsx    # Authentication state & session manager
        │   ├── ThemeContext.jsx   # Theme switcher (Light/Sepia/Dark)
        │   └── ToastContext.jsx   # Toast notifications
        ├── components/
        │   ├── layout/
        │   │   ├── AppLayout.jsx  # Authenticated shell (Sidebar + Header + Upload Modal)
        │   │   └── AuthLayout.jsx # Guest authentication shell
        │   ├── common/            # Sidebar, Header, Modal, ConfirmDialog, Spinner
        │   ├── books/             # UploadBookModal
        │   ├── ai/                # ExplainModal
        │   └── reader/            # Canvas-based PdfViewer
        └── pages/                 # Full Application Pages
            ├── LandingPage.jsx    # Public showcase page
            ├── LoginPage.jsx      # User sign-in
            ├── RegisterPage.jsx   # User registration
            ├── DashboardPage.jsx  # Analytics overview & quick actions
            ├── LibraryPage.jsx    # eBook shelf with search & filters
            ├── ReaderPage.jsx     # Document viewer & in-reader AI tools
            ├── BookChatPage.jsx   # "Ask Your Book" conversation
            ├── SummariesPage.jsx  # AI summary generation & archive
            ├── QuizzesPage.jsx    # Quiz generation & history
            ├── QuizTakePage.jsx   # Interactive quiz runner & review
            ├── FlashcardsPage.jsx # Active recall spaced repetition cards
            ├── NotesPage.jsx      # Personal knowledge notes
            ├── BookmarksPage.jsx  # Saved page bookmarks
            ├── AnalyticsPage.jsx  # Reading habit charts & progress
            ├── SearchPage.jsx     # Global multi-entity search
            ├── SettingsPage.jsx   # Profile & reader preferences
            └── NotFoundPage.jsx   # Custom 404 page
```

---

## API Documentation

When the backend is running, browse to:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

All endpoints under `/api/books`, `/api/reader`, `/api/ai`, `/api/quizzes`, `/api/flashcards`, `/api/notes`, `/api/bookmarks`, `/api/analytics`, `/api/search`, and `/api/settings` are protected by JWT Bearer authentication. Resources are verified against the authenticated user's ID to prevent horizontal privilege escalation.

---

## License

This project is licensed under the MIT License.
LivingBooks AI &copy; 2026. All rights reserved.
