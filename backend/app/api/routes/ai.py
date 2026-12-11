from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.ai import (
    SummaryGenerateRequest,
    SummaryResponse,
    ExplainRequest,
    ExplainResponse,
    ConversationCreate,
    ConversationResponse,
    MessageSend,
    MessageResponse
)
from app.services.ai_service import AIService
from app.services.summary_service import SummaryService
from app.services.book_chat_service import BookChatService
from app.services.concept_service import ConceptService

router = APIRouter(prefix="/ai", tags=["AI Features"])


@router.get("/status")
def get_ai_status():
    """Report whether AI credentials are configured and what provider is active."""
    return AIService.get_ai_status()


# --- Summaries ---

@router.post("/summaries/generate", response_model=SummaryResponse, status_code=status.HTTP_201_CREATED)
def generate_summary(
    data: SummaryGenerateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    summary = SummaryService.generate_summary(db, current_user, data)
    return SummaryResponse(
        id=summary.id,
        user_id=summary.user_id,
        book_id=summary.book_id,
        title=summary.title,
        summary_type=summary.summary_type,
        content=summary.content,
        source_chapter_or_page=summary.source_chapter_or_page,
        created_at=summary.created_at,
        book_title=summary.book.title if summary.book else "Unknown Book"
    )


@router.get("/summaries", response_model=List[SummaryResponse])
def list_summaries(
    book_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    summaries = SummaryService.get_summaries(db, current_user.id, book_id)
    return [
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
        for s in summaries
    ]


@router.get("/summaries/{summary_id}", response_model=SummaryResponse)
def get_summary(
    summary_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    s = SummaryService.get_summary_by_id(db, summary_id, current_user.id)
    return SummaryResponse(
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


@router.delete("/summaries/{summary_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_summary(
    summary_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    SummaryService.delete_summary(db, summary_id, current_user.id)
    return None


# --- Concept Explanation ---

@router.post("/explain", response_model=ExplainResponse)
def explain_concept(
    data: ExplainRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return ConceptService.explain_concept(db, current_user, data)


# --- Book Chat (Ask Your Book) ---

@router.get("/chat/conversations", response_model=List[ConversationResponse])
def list_conversations(
    book_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    conversations = BookChatService.list_conversations(db, current_user, book_id)
    results = []
    for c in conversations:
        results.append(
            ConversationResponse(
                id=c.id,
                user_id=c.user_id,
                book_id=c.book_id,
                title=c.title,
                created_at=c.created_at,
                updated_at=c.updated_at,
                book_title=c.book.title if c.book else "Unknown Book",
                messages=[
                    MessageResponse(
                        id=m.id,
                        conversation_id=m.conversation_id,
                        sender=m.sender,
                        content=m.content,
                        source_pages=m.source_pages,
                        created_at=m.created_at
                    )
                    for m in c.messages
                ]
            )
        )
    return results


@router.post("/chat/conversations", response_model=ConversationResponse)
def create_conversation(
    data: ConversationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    c = BookChatService.get_or_create_conversation(db, current_user, data.book_id, data.title)
    return ConversationResponse(
        id=c.id,
        user_id=c.user_id,
        book_id=c.book_id,
        title=c.title,
        created_at=c.created_at,
        updated_at=c.updated_at,
        book_title=c.book.title if c.book else "Unknown Book",
        messages=[]
    )


@router.get("/chat/conversations/{conversation_id}", response_model=ConversationResponse)
def get_conversation(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    c = BookChatService.get_conversation_history(db, current_user, conversation_id)
    return ConversationResponse(
        id=c.id,
        user_id=c.user_id,
        book_id=c.book_id,
        title=c.title,
        created_at=c.created_at,
        updated_at=c.updated_at,
        book_title=c.book.title if c.book else "Unknown Book",
        messages=[
            MessageResponse(
                id=m.id,
                conversation_id=m.conversation_id,
                sender=m.sender,
                content=m.content,
                source_pages=m.source_pages,
                created_at=m.created_at
            )
            for m in c.messages
        ]
    )


@router.post("/chat/conversations/{conversation_id}/messages", response_model=MessageResponse)
def send_chat_message(
    conversation_id: int,
    data: MessageSend,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    msg = BookChatService.ask_book(db, current_user, conversation_id, data.content)
    return MessageResponse(
        id=msg.id,
        conversation_id=msg.conversation_id,
        sender=msg.sender,
        content=msg.content,
        source_pages=msg.source_pages,
        created_at=msg.created_at
    )


@router.delete("/chat/conversations/{conversation_id}/messages", status_code=status.HTTP_204_NO_CONTENT)
def clear_chat_history(
    conversation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    BookChatService.clear_conversation(db, current_user, conversation_id)
    return None
