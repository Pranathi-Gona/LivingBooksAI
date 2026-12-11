import logging
from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book
from app.schemas.ai import ExplainRequest, ExplainResponse
from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class ConceptService:
    @staticmethod
    def explain_concept(db: Session, user: User, data: ExplainRequest) -> ExplainResponse:
        book_title = "General Reading"
        if data.book_id:
            book = db.query(Book).filter(Book.id == data.book_id, Book.user_id == user.id).first()
            if book:
                book_title = book.title

        concept = data.text.strip()
        if not concept:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Concept or passage text cannot be empty."
            )

        instructions = {
            "simple": "Explain this concept in plain, simple, jargon-free English as if explaining to a beginner student.",
            "detailed": "Provide an in-depth, rigorous conceptual explanation covering nuance, background, and implications.",
            "example": "Explain this concept through concrete, relatable real-world analogies and practical examples.",
            "step_by_step": "Break down this concept step-by-step into a logical progression that is easy to follow.",
            "points": "Explain this concept using concise, memorable bullet points highlighting the core mechanics."
        }
        instruction = instructions.get(data.explanation_type, instructions["simple"])

        explanation_text = ""
        if AIService.is_ai_configured():
            prompt = f"""You are an educational tutor in LivingBooks AI helping a student understand a concept from "{book_title}".
Style: {instruction}

Concept or Passage:
\"\"\"
{concept}
\"\"\"

Provide a clear, engaging explanation formatted nicely with Markdown.
"""
            try:
                explanation_text = AIService.generate_text(prompt)
            except Exception as e:
                logger.error(f"Live AI concept explanation error: {e}")
                explanation_text = None

        if not explanation_text:
            # Fallback offline explanation
            explanation_text = (
                f"### Analysis of Selected Passage:\n\n"
                f"> \"{concept}\"\n\n"
                f"**Key Focus:** The passage emphasizes core concepts from *{book_title}*.\n\n"
                f"*(Note: For dynamic AI-powered simple explanations, real-world examples, and analogies, please configure GEMINI_API_KEY in backend/.env)*"
            )

        return ExplainResponse(
            concept_text=concept,
            explanation=explanation_text,
            explanation_type=data.explanation_type,
            book_id=data.book_id,
            page_number=data.page_number
        )
