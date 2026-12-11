from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book
from app.models.reader import Note
from app.schemas.reader import NoteCreate, NoteUpdate


class NotesService:
    @staticmethod
    def create_note(db: Session, user: User, data: NoteCreate) -> Note:
        if data.book_id:
            book = db.query(Book).filter(Book.id == data.book_id, Book.user_id == user.id).first()
            if not book:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Associated book not found.")

        note = Note(
            user_id=user.id,
            book_id=data.book_id,
            page_number=data.page_number,
            title=data.title.strip(),
            content=data.content.strip(),
            color=data.color or "yellow"
        )
        db.add(note)
        db.commit()
        db.refresh(note)
        return note

    @staticmethod
    def get_notes(
        db: Session,
        user_id: int,
        book_id: Optional[int] = None,
        search: Optional[str] = None
    ) -> List[Note]:
        query = db.query(Note).filter(Note.user_id == user_id)
        if book_id:
            query = query.filter(Note.book_id == book_id)
        if search:
            term = f"%{search.strip()}%"
            query = query.filter(or_(Note.title.ilike(term), Note.content.ilike(term)))
        return query.order_by(Note.updated_at.desc()).all()

    @staticmethod
    def update_note(db: Session, user: User, note_id: int, data: NoteUpdate) -> Note:
        note = db.query(Note).filter(Note.id == note_id, Note.user_id == user.id).first()
        if not note:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")

        if data.title is not None:
            note.title = data.title.strip()
        if data.content is not None:
            note.content = data.content.strip()
        if data.color is not None:
            note.color = data.color
        if data.page_number is not None:
            note.page_number = data.page_number

        db.commit()
        db.refresh(note)
        return note

    @staticmethod
    def delete_note(db: Session, user: User, note_id: int) -> None:
        note = db.query(Note).filter(Note.id == note_id, Note.user_id == user.id).first()
        if not note:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found.")
        db.delete(note)
        db.commit()
