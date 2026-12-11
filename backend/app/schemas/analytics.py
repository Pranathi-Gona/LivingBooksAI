from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from app.schemas.book import BookResponse
from app.schemas.ai import SummaryResponse


class ReadingActivityPoint(BaseModel):
    date: str
    minutes: int
    pages: int


class CategoryCount(BaseModel):
    name: str
    count: int


class QuizSummaryStat(BaseModel):
    quiz_id: int
    title: str
    score: int
    total: int
    percentage: float
    date: str


class BookRecommendation(BaseModel):
    id: int
    title: str
    author: str
    category: str
    reason: str


class DashboardAnalyticsResponse(BaseModel):
    total_books: int
    books_reading: int
    books_completed: int
    total_reading_time_minutes: int
    reading_streak_days: int
    total_quizzes_taken: int
    average_quiz_score: float
    total_flashcards: int
    flashcards_needing_revision: int
    flashcards_known: int
    total_notes: int
    total_summaries: int
    reading_timeline: List[ReadingActivityPoint]
    category_distribution: List[CategoryCount]
    continue_reading: List[BookResponse]
    recent_summaries: List[SummaryResponse]
    recent_quiz_results: List[QuizSummaryStat]
    recommendations: List[BookRecommendation]
