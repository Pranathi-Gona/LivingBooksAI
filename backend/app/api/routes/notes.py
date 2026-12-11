from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.reader import NoteCreate, NoteUpdate, NoteResponse
from app.services.notes_service import NotesService

router = APIRouter(prefix="/notes", tags=["Notes"])


@router.post("", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
def create_note(
    data: NoteCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    note = NotesService.create_note(db, current_user, data)
    return NoteResponse(
        id=note.id,
        user_id=note.user_id,
        book_id=note.book_id,
        page_number=note.page_number,
        title=note.title,
        content=note.content,
        color=note.color,
        created_at=note.created_at,
        updated_at=note.updated_at,
        book_title=note.book.title if note.book else None
    )


@router.get("", response_model=List[NoteResponse])
def list_notes(
    book_id: Optional[int] = Query(None),
    search: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    notes = NotesService.get_notes(db, current_user.id, book_id, search)
    return [
        NoteResponse(
            id=n.id,
            user_id=n.user_id,
            book_id=n.book_id,
            page_number=n.page_number,
            title=n.title,
            content=n.content,
            color=n.color,
            created_at=n.created_at,
            updated_at=n.updated_at,
            book_title=n.book.title if n.book else None
        )
        for n in notes
    ]


@router.put("/{note_id}", response_model=NoteResponse)
def update_note(
    note_id: int,
    data: NoteUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    n = NotesService.update_note(db, current_user, note_id, data)
    return NoteResponse(
        id=n.id,
        user_id=n.user_id,
        book_id=n.book_id,
        page_number=n.page_number,
        title=n.title,
        content=n.content,
        color=n.color,
        created_at=n.created_at,
        updated_at=n.updated_at,
        book_title=n.book.title if n.book else None
    )


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(
    note_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    NotesService.delete_note(db, current_user, note_id)
    return None
