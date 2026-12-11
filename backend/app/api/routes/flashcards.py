from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.flashcard import (
    FlashcardGenerateRequest,
    FlashcardCreate,
    FlashcardUpdate,
    FlashcardStatusUpdate,
    FlashcardResponse
)
from app.services.flashcard_service import FlashcardService

router = APIRouter(prefix="/flashcards", tags=["Flashcards"])


@router.post("/generate", response_model=List[FlashcardResponse], status_code=status.HTTP_201_CREATED)
def generate_flashcards(
    data: FlashcardGenerateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    cards = FlashcardService.generate_flashcards(db, current_user, data)
    return [
        FlashcardResponse(
            id=c.id,
            user_id=c.user_id,
            book_id=c.book_id,
            front=c.front,
            back=c.back,
            source_page=c.source_page,
            review_status=c.review_status,
            last_reviewed_at=c.last_reviewed_at,
            created_at=c.created_at,
            book_title=c.book.title if c.book else "Unknown Book"
        )
        for c in cards
    ]


@router.post("", response_model=FlashcardResponse, status_code=status.HTTP_201_CREATED)
def create_flashcard(
    data: FlashcardCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    c = FlashcardService.create_card_manually(db, current_user, data)
    return FlashcardResponse(
        id=c.id,
        user_id=c.user_id,
        book_id=c.book_id,
        front=c.front,
        back=c.back,
        source_page=c.source_page,
        review_status=c.review_status,
        last_reviewed_at=c.last_reviewed_at,
        created_at=c.created_at,
        book_title=c.book.title if c.book else "Unknown Book"
    )


@router.get("", response_model=List[FlashcardResponse])
def list_flashcards(
    book_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    cards = FlashcardService.get_flashcards(db, current_user.id, book_id, status)
    return [
        FlashcardResponse(
            id=c.id,
            user_id=c.user_id,
            book_id=c.book_id,
            front=c.front,
            back=c.back,
            source_page=c.source_page,
            review_status=c.review_status,
            last_reviewed_at=c.last_reviewed_at,
            created_at=c.created_at,
            book_title=c.book.title if c.book else "Unknown Book"
        )
        for c in cards
    ]


@router.put("/{card_id}", response_model=FlashcardResponse)
def update_flashcard(
    card_id: int,
    data: FlashcardUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    c = FlashcardService.update_card(db, current_user, card_id, data)
    return FlashcardResponse(
        id=c.id,
        user_id=c.user_id,
        book_id=c.book_id,
        front=c.front,
        back=c.back,
        source_page=c.source_page,
        review_status=c.review_status,
        last_reviewed_at=c.last_reviewed_at,
        created_at=c.created_at,
        book_title=c.book.title if c.book else "Unknown Book"
    )


@router.patch("/{card_id}/status", response_model=FlashcardResponse)
def update_flashcard_status(
    card_id: int,
    data: FlashcardStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    c = FlashcardService.update_review_status(db, current_user, card_id, data.review_status)
    return FlashcardResponse(
        id=c.id,
        user_id=c.user_id,
        book_id=c.book_id,
        front=c.front,
        back=c.back,
        source_page=c.source_page,
        review_status=c.review_status,
        last_reviewed_at=c.last_reviewed_at,
        created_at=c.created_at,
        book_title=c.book.title if c.book else "Unknown Book"
    )


@router.delete("/{card_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_flashcard(
    card_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    FlashcardService.delete_card(db, current_user, card_id)
    return None
