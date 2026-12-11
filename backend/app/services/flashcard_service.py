import re
import json
import logging
import datetime
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book, DocumentChunk
from app.models.learning import Flashcard, LearningActivity
from app.schemas.flashcard import (
    FlashcardGenerateRequest,
    FlashcardCreate,
    FlashcardUpdate,
    FlashcardStatusUpdate,
    FlashcardResponse
)
from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class FlashcardService:
    @staticmethod
    def generate_flashcards(db: Session, user: User, data: FlashcardGenerateRequest) -> List[Flashcard]:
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
                detail="No extracted document text available to generate flashcards."
            )

        words = []
        default_page = chunks[0].page_number if chunks else 1
        for c in chunks:
            words.extend(c.content.split())
            if len(words) > 4000:
                break
        doc_text = " ".join(words)

        cards_data: List[Dict[str, Any]] = []

        if AIService.is_ai_configured():
            prompt = f"""You are a master study coach for LivingBooks AI.
Generate {data.count} high-yield study flashcards based on this book text.

Book: "{book.title}" by {book.author}

Text:
\"\"\"
{doc_text}
\"\"\"

Return ONLY a valid JSON array of objects with no markdown fences or intro:
[
  {{
    "front": "Term, Concept, or Key Question",
    "back": "Clear concise definition or explanation",
    "page": {default_page}
  }}
]
"""
            try:
                raw_response = AIService.generate_text(prompt)
                if raw_response:
                    cleaned = re.sub(r"^```(?:json)?\s*", "", raw_response.strip(), flags=re.MULTILINE)
                    cleaned = re.sub(r"```$", "", cleaned.strip(), flags=re.MULTILINE).strip()
                    parsed = json.loads(cleaned)
                    if isinstance(parsed, list):
                        cards_data = parsed
            except Exception as e:
                logger.warning(f"Live AI flashcard generation error: {e}")

        if not cards_data:
            # Deterministic fallback extraction
            raw_splits = [s.strip() for s in re.split(r'[.!?]+', doc_text) if len(s.strip()) > 15]
            sentences = raw_splits if raw_splits else ([doc_text[:120]] if doc_text else [f"Core learning ideas from {book.title}"])
            count = min(data.count, max(3, len(sentences)))
            for i in range(count):
                sent = sentences[i % len(sentences)]
                parts = sent.split(" is ", 1)
                if len(parts) == 2:
                    front = parts[0].strip()
                    back = f"Is {parts[1].strip()}"
                else:
                    front = f"Key Concept #{i + 1} ({book.title})"
                    back = sent

                cards_data.append({
                    "front": front[:150],
                    "back": back,
                    "page": default_page
                })

        created_cards = []
        for item in cards_data:
            card = Flashcard(
                user_id=user.id,
                book_id=book.id,
                front=item.get("front", "Concept").strip(),
                back=item.get("back", "Definition").strip(),
                source_page=item.get("page", default_page),
                review_status="new"
            )
            db.add(card)
            created_cards.append(card)

        # Record activity
        act = LearningActivity(
            user_id=user.id,
            activity_type="flashcards",
            description=f"Generated {len(created_cards)} flashcards for: {book.title}",
            entity_id=book.id
        )
        db.add(act)

        db.commit()
        for c in created_cards:
            db.refresh(c)
        return created_cards

    @staticmethod
    def create_card_manually(db: Session, user: User, data: FlashcardCreate) -> Flashcard:
        book = db.query(Book).filter(Book.id == data.book_id, Book.user_id == user.id).first()
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book not found or unauthorized."
            )

        card = Flashcard(
            user_id=user.id,
            book_id=book.id,
            front=data.front.strip(),
            back=data.back.strip(),
            source_page=data.source_page,
            review_status="new"
        )
        db.add(card)
        db.commit()
        db.refresh(card)
        return card

    @staticmethod
    def get_flashcards(
        db: Session,
        user_id: int,
        book_id: Optional[int] = None,
        status_filter: Optional[str] = None
    ) -> List[Flashcard]:
        query = db.query(Flashcard).filter(Flashcard.user_id == user_id)
        if book_id:
            query = query.filter(Flashcard.book_id == book_id)
        if status_filter and status_filter != "all":
            query = query.filter(Flashcard.review_status == status_filter)
        return query.order_by(Flashcard.created_at.desc()).all()

    @staticmethod
    def update_card(db: Session, user: User, card_id: int, data: FlashcardUpdate) -> Flashcard:
        card = db.query(Flashcard).filter(Flashcard.id == card_id, Flashcard.user_id == user.id).first()
        if not card:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Flashcard not found.")

        if data.front is not None:
            card.front = data.front.strip()
        if data.back is not None:
            card.back = data.back.strip()
        if data.source_page is not None:
            card.source_page = data.source_page
        if data.review_status is not None:
            card.review_status = data.review_status
            card.last_reviewed_at = datetime.datetime.utcnow()

        db.commit()
        db.refresh(card)
        return card

    @staticmethod
    def update_review_status(db: Session, user: User, card_id: int, status_str: str) -> Flashcard:
        card = db.query(Flashcard).filter(Flashcard.id == card_id, Flashcard.user_id == user.id).first()
        if not card:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Flashcard not found.")

        card.review_status = status_str
        card.last_reviewed_at = datetime.datetime.utcnow()
        db.commit()
        db.refresh(card)
        return card

    @staticmethod
    def delete_card(db: Session, user: User, card_id: int) -> None:
        card = db.query(Flashcard).filter(Flashcard.id == card_id, Flashcard.user_id == user.id).first()
        if not card:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Flashcard not found.")
        db.delete(card)
        db.commit()
