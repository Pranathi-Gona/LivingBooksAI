import datetime
import logging
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book, DocumentChunk
from app.models.learning import Conversation, Message, LearningActivity
from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class BookChatService:
    @staticmethod
    def get_or_create_conversation(db: Session, user: User, book_id: int, title: Optional[str] = None) -> Conversation:
        book = db.query(Book).filter(Book.id == book_id, Book.user_id == user.id).first()
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book not found or access unauthorized."
            )

        conversation = db.query(Conversation).filter(
            Conversation.book_id == book_id,
            Conversation.user_id == user.id
        ).order_by(Conversation.updated_at.desc()).first()

        if not conversation:
            conv_title = title or f"Discussion: {book.title}"
            conversation = Conversation(
                user_id=user.id,
                book_id=book.id,
                title=conv_title[:255]
            )
            db.add(conversation)
            db.commit()
            db.refresh(conversation)

        return conversation

    @staticmethod
    def ask_book(
        db: Session,
        user: User,
        conversation_id: int,
        query: str
    ) -> Message:
        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user.id
        ).first()
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or access unauthorized."
            )

        book = db.query(Book).filter(Book.id == conversation.book_id, Book.user_id == user.id).first()
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Associated book not found."
            )

        # 1. Record the user message
        user_msg = Message(
            conversation_id=conversation.id,
            sender="user",
            content=query.strip(),
            source_pages=None
        )
        db.add(user_msg)
        db.commit()

        # 2. Retrieve book chunks
        raw_chunks = db.query(DocumentChunk).filter(DocumentChunk.book_id == book.id).all()
        chunk_dicts = [
            {
                "chunk_index": c.chunk_index,
                "page_number": c.page_number,
                "content": c.content
            }
            for c in raw_chunks
        ]

        relevant_chunks = AIService.retrieve_relevant_chunks(query, chunk_dicts, top_k=4)

        source_pages_str = None
        assistant_content = ""

        if not relevant_chunks:
            assistant_content = (
                f"I searched \"{book.title}\", but the information requested was not found in the book's content. "
                "Please check the spelling or ask about a concept present in this book."
            )
        else:
            pages = sorted(list(set(c["page_number"] for c in relevant_chunks)))
            source_pages_str = f"Page {pages[0]}" if len(pages) == 1 else f"Pages {', '.join(map(str, pages))}"

            if AIService.is_ai_configured():
                context_passages = "\n\n---\n\n".join([
                    f"[Page {c['page_number']}]: {c['content']}"
                    for c in relevant_chunks
                ])

                prompt = f"""You are the intelligent reading assistant for LivingBooks AI.
You are answering a reader's question about the book "{book.title}" by {book.author}.

Instructions:
- Base your answer strictly and accurately on the provided excerpts from the book.
- If the excerpts do not contain the answer, state honestly that the book does not mention this.
- Explain concepts clearly and concisely.
- Cite the relevant page numbers from the excerpts.

Excerpts from the book:
{context_passages}

User Question:
{query}
"""
                try:
                    assistant_content = AIService.generate_text(prompt)
                except Exception as e:
                    logger.error(f"Live AI chat generation error: {e}")
                    assistant_content = None

            if not assistant_content:
                # Offline fallback with grounded excerpt
                top_chunk = relevant_chunks[0]
                assistant_content = (
                    f"**Relevant Excerpt from {book.title} (Page {top_chunk['page_number']}):**\n\n"
                    f"> \"{top_chunk['content'][:450]}...\"\n\n"
                    f"*(Note: To generate full conversational natural-language answers, configure GEMINI_API_KEY in backend/.env)*"
                )

        # 3. Save assistant response
        assistant_msg = Message(
            conversation_id=conversation.id,
            sender="assistant",
            content=assistant_content,
            source_pages=source_pages_str
        )
        db.add(assistant_msg)

        conversation.updated_at = datetime.datetime.utcnow()
        db.commit()
        db.refresh(assistant_msg)

        return assistant_msg

    @staticmethod
    def get_conversation_history(db: Session, user: User, conversation_id: int) -> Conversation:
        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user.id
        ).first()
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or access unauthorized."
            )
        return conversation

    @staticmethod
    def list_conversations(db: Session, user: User, book_id: Optional[int] = None) -> List[Conversation]:
        query = db.query(Conversation).filter(Conversation.user_id == user.id)
        if book_id:
            query = query.filter(Conversation.book_id == book_id)
        return query.order_by(Conversation.updated_at.desc()).all()

    @staticmethod
    def clear_conversation(db: Session, user: User, conversation_id: int) -> None:
        conversation = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user.id
        ).first()
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found."
            )
        db.query(Message).filter(Message.conversation_id == conversation.id).delete()
        db.commit()
