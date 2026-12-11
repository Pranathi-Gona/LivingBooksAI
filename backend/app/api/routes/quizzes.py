from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.quiz import (
    QuizGenerateRequest,
    QuizPublicResponse,
    QuizSubmitRequest,
    QuizResultResponse,
    QuizHistoryItem
)
from app.services.quiz_service import QuizService

router = APIRouter(prefix="/quizzes", tags=["Quizzes"])


@router.post("/generate", response_model=QuizPublicResponse, status_code=status.HTTP_201_CREATED)
def generate_quiz(
    data: QuizGenerateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    quiz = QuizService.generate_quiz(db, current_user, data)
    return QuizService.get_quiz_for_taking(db, current_user, quiz.id)


@router.get("", response_model=List[QuizPublicResponse])
def list_quizzes(
    book_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return QuizService.get_user_quizzes(db, current_user.id, book_id)


@router.get("/history/all", response_model=List[QuizHistoryItem])
def get_quiz_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return QuizService.get_quiz_history(db, current_user.id)


@router.get("/{quiz_id}", response_model=QuizPublicResponse)
def get_quiz(
    quiz_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return QuizService.get_quiz_for_taking(db, current_user, quiz_id)


@router.post("/{quiz_id}/submit", response_model=QuizResultResponse)
def submit_quiz(
    quiz_id: int,
    data: QuizSubmitRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return QuizService.submit_quiz_answers(db, current_user, quiz_id, data)
