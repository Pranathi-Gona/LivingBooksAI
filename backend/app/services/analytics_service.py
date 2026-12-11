import datetime
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.user import User
from app.models.book import Book
from app.models.reader import ReadingProgress, ReadingSession, Note, Bookmark
from app.models.learning import Summary, Quiz, QuizAttempt, Flashcard, LearningActivity
from app.schemas.analytics import (
    DashboardAnalyticsResponse,
    ReadingActivityPoint,
    CategoryCount,
    QuizSummaryStat,
    BookRecommendation
)
from app.schemas.book import BookResponse
from app.schemas.ai import SummaryResponse


class AnalyticsService:
    @staticmethod
    def get_dashboard_analytics(db: Session, user: User) -> DashboardAnalyticsResponse:
        # 1. Book counts
        total_books = db.query(func.count(Book.id)).filter(Book.user_id == user.id).scalar() or 0
        books_reading = db.query(func.count(Book.id)).filter(Book.user_id == user.id, Book.reading_status == "reading").scalar() or 0
        books_completed = db.query(func.count(Book.id)).filter(Book.user_id == user.id, Book.reading_status == "completed").scalar() or 0

        # 2. Reading time & sessions
        total_seconds = db.query(func.sum(ReadingSession.duration_seconds)).filter(ReadingSession.user_id == user.id).scalar() or 0
        total_reading_time_minutes = int(total_seconds // 60)

        # 3. Reading streak calculation
        session_dates = db.query(ReadingSession.session_date).filter(
            ReadingSession.user_id == user.id
        ).distinct().order_by(ReadingSession.session_date.desc()).all()
        dates_set = {d[0] for d in session_dates if d[0]}

        today = datetime.date.today()
        streak = 0
        check_date = today

        # If read today, streak starts from today; if not read today, check if read yesterday
        if check_date in dates_set:
            while check_date in dates_set:
                streak += 1
                check_date -= datetime.timedelta(days=1)
        elif (check_date - datetime.timedelta(days=1)) in dates_set:
            check_date -= datetime.timedelta(days=1)
            while check_date in dates_set:
                streak += 1
                check_date -= datetime.timedelta(days=1)

        # 4. Quizzes
        total_quizzes_taken = db.query(func.count(QuizAttempt.id)).filter(QuizAttempt.user_id == user.id).scalar() or 0
        avg_score = db.query(func.avg(QuizAttempt.percentage)).filter(QuizAttempt.user_id == user.id).scalar() or 0.0

        # 5. Flashcards
        total_flashcards = db.query(func.count(Flashcard.id)).filter(Flashcard.user_id == user.id).scalar() or 0
        fc_needs_revision = db.query(func.count(Flashcard.id)).filter(
            Flashcard.user_id == user.id,
            Flashcard.review_status == "needs_revision"
        ).scalar() or 0
        fc_known = db.query(func.count(Flashcard.id)).filter(
            Flashcard.user_id == user.id,
            Flashcard.review_status == "known"
        ).scalar() or 0

        # 6. Notes & Summaries
        total_notes = db.query(func.count(Note.id)).filter(Note.user_id == user.id).scalar() or 0
        total_summaries = db.query(func.count(Summary.id)).filter(Summary.user_id == user.id).scalar() or 0

        # 7. Timeline for past 7 days
        reading_timeline: List[ReadingActivityPoint] = []
        for i in range(6, -1, -1):
            day = today - datetime.timedelta(days=i)
            day_str = day.strftime("%b %d")
            day_sessions = db.query(ReadingSession).filter(
                ReadingSession.user_id == user.id,
                ReadingSession.session_date == day
            ).all()
            mins = sum(s.duration_seconds for s in day_sessions) // 60
            pages = sum(s.pages_read for s in day_sessions)
            reading_timeline.append(ReadingActivityPoint(date=day_str, minutes=mins, pages=pages))

        # 8. Category distribution
        category_rows = db.query(Book.category, func.count(Book.id)).filter(
            Book.user_id == user.id
        ).group_by(Book.category).all()
        category_distribution = [CategoryCount(name=cat or "General", count=cnt) for cat, cnt in category_rows]

        # 9. Continue reading books
        continue_books_models = db.query(Book).filter(
            Book.user_id == user.id
        ).order_by(Book.last_opened_at.desc()).limit(4).all()

        continue_reading: List[BookResponse] = []
        for b in continue_books_models:
            cur_p = b.reading_progress.current_page if b.reading_progress else 1
            prog_pct = b.reading_progress.progress_percentage if b.reading_progress else 0.0
            continue_reading.append(BookResponse(
                id=b.id,
                user_id=b.user_id,
                title=b.title,
                author=b.author,
                description=b.description,
                original_filename=b.original_filename,
                file_size=b.file_size,
                total_pages=b.total_pages,
                cover_image_path=b.cover_image_path,
                category=b.category,
                tags=b.tags,
                is_favorite=b.is_favorite,
                reading_status=b.reading_status,
                is_processed=b.is_processed,
                processing_error=b.processing_error,
                created_at=b.created_at,
                last_opened_at=b.last_opened_at,
                current_page=cur_p,
                progress_percentage=prog_pct
            ))

        # 10. Recent summaries
        recent_summaries_models = db.query(Summary).filter(
            Summary.user_id == user.id
        ).order_by(Summary.created_at.desc()).limit(3).all()
        recent_summaries = [
            SummaryResponse(
                id=s.id,
                user_id=s.user_id,
                book_id=s.book_id,
                title=s.title,
                summary_type=s.summary_type,
                content=s.content,
                source_chapter_or_page=s.source_chapter_or_page,
                created_at=s.created_at,
                book_title=s.book.title if s.book else "Unknown Book"
            )
            for s in recent_summaries_models
        ]

        # 11. Recent quiz results
        recent_quiz_attempts = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user.id
        ).order_by(QuizAttempt.completed_at.desc()).limit(3).all()
        recent_quiz_results = [
            QuizSummaryStat(
                quiz_id=qa.quiz_id,
                title=qa.quiz.title if qa.quiz else "Quiz",
                score=qa.score,
                total=qa.total_questions,
                percentage=qa.percentage,
                date=qa.completed_at.strftime("%b %d, %Y")
            )
            for qa in recent_quiz_attempts
        ]

        # 12. Personalized Recommendations
        recommendations = AnalyticsService._generate_recommendations(db, user)

        return DashboardAnalyticsResponse(
            total_books=total_books,
            books_reading=books_reading,
            books_completed=books_completed,
            total_reading_time_minutes=total_reading_time_minutes,
            reading_streak_days=streak,
            total_quizzes_taken=total_quizzes_taken,
            average_quiz_score=round(float(avg_score), 1),
            total_flashcards=total_flashcards,
            flashcards_needing_revision=fc_needs_revision,
            flashcards_known=fc_known,
            total_notes=total_notes,
            total_summaries=total_summaries,
            reading_timeline=reading_timeline,
            category_distribution=category_distribution,
            continue_reading=continue_reading,
            recent_summaries=recent_summaries,
            recent_quiz_results=recent_quiz_results,
            recommendations=recommendations
        )

    @staticmethod
    def _generate_recommendations(db: Session, user: User) -> List[BookRecommendation]:
        """Grounded recommendations based on user's actual library and reading activity."""
        user_books = db.query(Book).filter(Book.user_id == user.id).all()
        if not user_books:
            return []

        # Find favorites or completed books
        fav_or_completed = [b for b in user_books if b.is_favorite or b.reading_status == "completed"]
        reference_categories = set(b.category for b in fav_or_completed if b.category)

        recommendations = []
        for b in user_books:
            if b.reading_status == "not_started":
                reason = "In your library and not yet started."
                if b.category in reference_categories:
                    reason = f"Matches your interest in '{b.category}' based on your favorite readings."
                recommendations.append(BookRecommendation(
                    id=b.id,
                    title=b.title,
                    author=b.author,
                    category=b.category,
                    reason=reason
                ))
            elif b.reading_status == "reading" and b.reading_progress and b.reading_progress.progress_percentage < 50:
                recommendations.append(BookRecommendation(
                    id=b.id,
                    title=b.title,
                    author=b.author,
                    category=b.category,
                    reason=f"You are currently reading this ({int(b.reading_progress.progress_percentage)}% progress). Great time to continue!"
                ))

        return recommendations[:4]
