import datetime
import logging
from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book, DocumentChunk
from app.models.learning import Summary, LearningActivity
from app.schemas.ai import SummaryGenerateRequest
from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class SummaryService:
    @staticmethod
    def generate_summary(db: Session, user: User, data: SummaryGenerateRequest) -> Summary:
        book = db.query(Book).filter(Book.id == data.book_id, Book.user_id == user.id).first()
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book not found or access unauthorized."
            )

        # Retrieve relevant chunks
        chunks = db.query(DocumentChunk).filter(DocumentChunk.book_id == book.id).order_by(DocumentChunk.chunk_index).all()
        if not chunks:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No extracted text is available for this book to generate a summary. The document may be scanned or empty."
            )

        # Filter by chapter/page range if provided
        selected_text = ""
        if data.chapter_or_page_range:
            try:
                # E.g. "5" or "5-10"
                if "-" in data.chapter_or_page_range:
                    start_p, end_p = map(int, data.chapter_or_page_range.split("-"))
                    filtered = [c for c in chunks if start_p <= c.page_number <= end_p]
                else:
                    target_p = int(data.chapter_or_page_range)
                    filtered = [c for c in chunks if c.page_number == target_p]
                if filtered:
                    chunks = filtered
            except Exception:
                pass  # Fall back to all chunks if parse fails

        # Consolidate text (up to ~6000 words for safe prompt window)
        words = []
        for c in chunks:
            words.extend(c.content.split())
            if len(words) > 6000:
                break
        doc_sample = " ".join(words)

        summary_content = ""
        is_ai_live = AIService.is_ai_configured()

        if is_ai_live:
            prompt_styles = {
                "full": "Provide a comprehensive, high-quality, structured summary of the main arguments, themes, and conclusions in this book.",
                "chapter": f"Provide a detailed summary of the designated section/chapter ({data.chapter_or_page_range or 'selected'}).",
                "selected": "Provide an insightful synthesis of this excerpt.",
                "bullets": "Summarize the key points and core ideas into clear, readable bullet points.",
                "key_takeaways": "List the top 5-7 actionable insights and vital takeaways from this reading."
            }
            style_instruction = prompt_styles.get(data.summary_type, prompt_styles["full"])
            
            prompt = f"""You are an expert reading tutor and academic researcher for LivingBooks AI.
Book Title: "{book.title}" by {book.author}
Task: {style_instruction}

Document Content:
\"\"\"
{doc_sample}
\"\"\"

Format your output with clear markdown headings, bullet points where appropriate, and a concluding summary.
"""
            try:
                summary_content = AIService.generate_text(prompt)
            except Exception as e:
                logger.error(f"Live AI summary generation failed: {e}")
                summary_content = None

        if not summary_content:
            # Honest offline extractive summary fallback
            offline_extract = AIService.extractive_summary(doc_sample, max_sentences=8)
            notice = "[Offline Extractive Summary - Configure GEMINI_API_KEY in backend/.env for generative synthesis]\n\n"
            summary_content = f"{notice}### Key Passages from {book.title}:\n\n{offline_extract}"

        title_type_label = {
            "full": "Complete Book Summary",
            "chapter": f"Chapter/Section Summary ({data.chapter_or_page_range or 'Selected'})",
            "selected": "Excerpt Summary",
            "bullets": "Bullet Points & Key Notes",
            "key_takeaways": "Key Takeaways & Actionable Insights"
        }.get(data.summary_type, "Summary")

        summary_title = f"{title_type_label}: {book.title}"

        # Persist summary
        summary = Summary(
            user_id=user.id,
            book_id=book.id,
            title=summary_title,
            summary_type=data.summary_type,
            content=summary_content,
            source_chapter_or_page=data.chapter_or_page_range
        )
        db.add(summary)

        # Record activity
        act = LearningActivity(
            user_id=user.id,
            activity_type="summary",
            description=f"Generated {data.summary_type} summary for: {book.title}",
            entity_id=book.id
        )
        db.add(act)

        db.commit()
        db.refresh(summary)
        return summary

    @staticmethod
    def get_summaries(db: Session, user_id: int, book_id: Optional[int] = None) -> List[Summary]:
        query = db.query(Summary).filter(Summary.user_id == user_id)
        if book_id:
            query = query.filter(Summary.book_id == book_id)
        return query.order_by(Summary.created_at.desc()).all()

    @staticmethod
    def get_summary_by_id(db: Session, summary_id: int, user_id: int) -> Summary:
        summary = db.query(Summary).filter(Summary.id == summary_id, Summary.user_id == user_id).first()
        if not summary:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Summary not found."
            )
        return summary

    @staticmethod
    def delete_summary(db: Session, summary_id: int, user_id: int) -> None:
        summary = SummaryService.get_summary_by_id(db, summary_id, user_id)
        db.delete(summary)
        db.commit()
