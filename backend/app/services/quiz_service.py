import re
import json
import logging
import datetime
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book, DocumentChunk
from app.models.learning import Quiz, QuizQuestion, QuizAttempt, QuizAnswer, LearningActivity
from app.schemas.quiz import (
    QuizGenerateRequest,
    QuizPublicResponse,
    QuizQuestionPublicResponse,
    QuizQuestionReviewResponse,
    QuizSubmitRequest,
    QuizResultResponse,
    QuizHistoryItem
)
from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class QuizService:
    @staticmethod
    def generate_quiz(db: Session, user: User, data: QuizGenerateRequest) -> Quiz:
        book = db.query(Book).filter(Book.id == data.book_id, Book.user_id == user.id).first()
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book not found or access unauthorized."
            )

        chunks = db.query(DocumentChunk).filter(DocumentChunk.book_id == book.id).all()
        if not chunks:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No extracted document text available to generate a quiz."
            )

        # Sample up to ~4000 words from chunks
        words = []
        sampled_pages = []
        for c in chunks:
            words.extend(c.content.split())
            sampled_pages.append(c.page_number)
            if len(words) > 4000:
                break
        doc_text = " ".join(words)
        default_page = sampled_pages[0] if sampled_pages else 1

        generated_questions_data: List[Dict[str, Any]] = []

        if AIService.is_ai_configured():
            prompt = f"""You are an educational assessment expert for LivingBooks AI.
Generate a high-quality {data.difficulty} quiz consisting of exactly {data.num_questions} multiple-choice questions based on the following book text.

Book: "{book.title}" by {book.author}
Difficulty: {data.difficulty}

Text Excerpt:
\"\"\"
{doc_text}
\"\"\"

Return ONLY a valid JSON array of objects with no markdown fences, no surrounding commentary.
Each object must have this exact structure:
[
  {{
    "question": "Question text here?",
    "options": ["Option A", "Option B", "Option C", "Option D"],
    "correct_index": 0,
    "explanation": "Detailed explanation of why this answer is correct based on the text.",
    "page": {default_page}
  }}
]
"""
            try:
                raw_response = AIService.generate_text(prompt)
                if raw_response:
                    # Clean potential markdown fences
                    cleaned = re.sub(r"^```(?:json)?\s*", "", raw_response.strip(), flags=re.MULTILINE)
                    cleaned = re.sub(r"```$", "", cleaned.strip(), flags=re.MULTILINE).strip()
                    parsed = json.loads(cleaned)
                    if isinstance(parsed, list):
                        generated_questions_data = parsed
            except Exception as e:
                logger.warning(f"Live AI quiz generation failed or returned invalid JSON: {e}")

        # Fallback question generator if AI response was empty or unparseable
        if not generated_questions_data:
            # Generate deterministic fallback questions from extracted sentences
            raw_splits = [s.strip() for s in re.split(r'[.!?]+', doc_text) if len(s.strip()) > 15]
            sentences = raw_splits if raw_splits else ([doc_text[:120]] if doc_text else [f"Foundational concepts from {book.title}"])
            count = min(data.num_questions, max(3, len(sentences)))
            for i in range(count):
                base_sent = sentences[i % len(sentences)]
                generated_questions_data.append({
                    "question": f"According to '{book.title}', which statement aligns with the text: \"{base_sent[:60]}...\"?",
                    "options": [
                        base_sent[:100],
                        f"The text completely contradicts this statement.",
                        f"This topic is explicitly mentioned as irrelevant in Chapter {i + 1}.",
                        f"None of the above applies."
                    ],
                    "correct_index": 0,
                    "explanation": f"Grounded directly in the text of '{book.title}': \"{base_sent}\"",
                    "page": default_page
                })

        # Create Quiz record
        quiz_title = f"{data.difficulty.title()} Quiz: {book.title}"
        quiz = Quiz(
            user_id=user.id,
            book_id=book.id,
            title=quiz_title,
            difficulty=data.difficulty,
            topic_or_chapter=data.topic_or_chapter
        )
        db.add(quiz)
        db.commit()
        db.refresh(quiz)

        # Save Quiz Questions
        for q_data in generated_questions_data:
            options = q_data.get("options", ["Option A", "Option B", "Option C", "Option D"])
            if len(options) < 2:
                options = ["True", "False"]
            correct_idx = int(q_data.get("correct_index", 0))
            if correct_idx >= len(options):
                correct_idx = 0

            q_record = QuizQuestion(
                quiz_id=quiz.id,
                question_text=q_data.get("question", "Question text"),
                question_type="multiple_choice",
                options=options,
                correct_option_index=correct_idx,
                explanation=q_data.get("explanation", "Correct based on the book text."),
                source_page=q_data.get("page", default_page)
            )
            db.add(q_record)

        # Record activity
        act = LearningActivity(
            user_id=user.id,
            activity_type="quiz",
            description=f"Generated quiz: {quiz.title}",
            entity_id=quiz.id
        )
        db.add(act)

        db.commit()
        db.refresh(quiz)
        return quiz

    @staticmethod
    def get_quiz_for_taking(db: Session, user: User, quiz_id: int) -> QuizPublicResponse:
        """Return quiz with questions WITHOUT exposing answers or explanations."""
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id, Quiz.user_id == user.id).first()
        if not quiz:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Quiz not found or unauthorized access."
            )

        book = db.query(Book).filter(Book.id == quiz.book_id).first()

        public_questions = [
            QuizQuestionPublicResponse(
                id=q.id,
                question_text=q.question_text,
                question_type=q.question_type,
                options=q.options,
                source_page=q.source_page
            )
            for q in quiz.questions
        ]

        return QuizPublicResponse(
            id=quiz.id,
            book_id=quiz.book_id,
            title=quiz.title,
            difficulty=quiz.difficulty,
            topic_or_chapter=quiz.topic_or_chapter,
            created_at=quiz.created_at,
            book_title=book.title if book else "Unknown",
            questions=public_questions
        )

    @staticmethod
    def submit_quiz_answers(db: Session, user: User, quiz_id: int, data: QuizSubmitRequest) -> QuizResultResponse:
        quiz = db.query(Quiz).filter(Quiz.id == quiz_id, Quiz.user_id == user.id).first()
        if not quiz:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Quiz not found or unauthorized."
            )

        total_questions = len(quiz.questions)
        if total_questions == 0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Quiz has no questions.")

        correct_count = 0
        answer_records = []
        review_questions = []

        for q in quiz.questions:
            user_selected = data.answers.get(q.id, -1)
            is_correct = (user_selected == q.correct_option_index)
            if is_correct:
                correct_count += 1

            review_questions.append(
                QuizQuestionReviewResponse(
                    id=q.id,
                    question_text=q.question_text,
                    question_type=q.question_type,
                    options=q.options,
                    correct_option_index=q.correct_option_index,
                    explanation=q.explanation,
                    source_page=q.source_page
                )
            )

            answer_records.append({
                "question_id": q.id,
                "selected_option_index": user_selected,
                "is_correct": is_correct
            })

        percentage = round((correct_count / total_questions) * 100, 1)

        # Save Attempt
        attempt = QuizAttempt(
            user_id=user.id,
            quiz_id=quiz.id,
            score=correct_count,
            total_questions=total_questions,
            percentage=percentage,
            completed_at=datetime.datetime.utcnow()
        )
        db.add(attempt)
        db.commit()
        db.refresh(attempt)

        # Save Individual Answers
        for ans in answer_records:
            qa = QuizAnswer(
                attempt_id=attempt.id,
                question_id=ans["question_id"],
                selected_option_index=ans["selected_option_index"],
                is_correct=ans["is_correct"]
            )
            db.add(qa)

        # Record activity
        act = LearningActivity(
            user_id=user.id,
            activity_type="quiz_attempt",
            description=f"Completed {quiz.title} - Score: {correct_count}/{total_questions} ({percentage}%)",
            entity_id=quiz.id
        )
        db.add(act)

        db.commit()

        return QuizResultResponse(
            attempt_id=attempt.id,
            quiz_id=quiz.id,
            score=correct_count,
            total_questions=total_questions,
            percentage=percentage,
            completed_at=attempt.completed_at,
            questions=review_questions,
            user_answers=data.answers
        )

    @staticmethod
    def get_user_quizzes(db: Session, user_id: int, book_id: Optional[int] = None) -> List[QuizPublicResponse]:
        query = db.query(Quiz).filter(Quiz.user_id == user_id)
        if book_id:
            query = query.filter(Quiz.book_id == book_id)
        quizzes = query.order_by(Quiz.created_at.desc()).all()

        results = []
        for q in quizzes:
            book = db.query(Book).filter(Book.id == q.book_id).first()
            results.append(
                QuizPublicResponse(
                    id=q.id,
                    book_id=q.book_id,
                    title=q.title,
                    difficulty=q.difficulty,
                    topic_or_chapter=q.topic_or_chapter,
                    created_at=q.created_at,
                    book_title=book.title if book else "Unknown",
                    questions=[
                        QuizQuestionPublicResponse(
                            id=item.id,
                            question_text=item.question_text,
                            question_type=item.question_type,
                            options=item.options,
                            source_page=item.source_page
                        )
                        for item in q.questions
                    ]
                )
            )
        return results

    @staticmethod
    def get_quiz_history(db: Session, user_id: int) -> List[QuizHistoryItem]:
        attempts = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user_id
        ).order_by(QuizAttempt.completed_at.desc()).all()

        results = []
        for att in attempts:
            quiz = db.query(Quiz).filter(Quiz.id == att.quiz_id).first()
            book = db.query(Book).filter(Book.id == quiz.book_id).first() if quiz else None
            results.append(
                QuizHistoryItem(
                    attempt_id=att.id,
                    quiz_id=att.quiz_id,
                    quiz_title=quiz.title if quiz else "Quiz",
                    book_title=book.title if book else "Unknown Book",
                    score=att.score,
                    total_questions=att.total_questions,
                    percentage=att.percentage,
                    completed_at=att.completed_at
                )
            )
        return results
