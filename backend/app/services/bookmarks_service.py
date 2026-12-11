from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.book import Book
from app.models.reader import Bookmark
from app.schemas.reader import BookmarkCreate


class BookmarksService:
    @staticmethod
    def create_bookmark(db: Session, user: User, data: BookmarkCreate) -> Bookmark:
        book = db.query(Book).filter(Book.id == data.book_id, Book.user_id == user.id).first()
        if not book:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")

        # Check if already bookmarked on this page
        existing = db.query(Bookmark).filter(
            Bookmark.book_id == data.book_id,
            Bookmark.user_id == user.id,
            Bookmark.page_number == data.page_number
        ).first()

        if existing:
            # Update existing
            existing.title = data.title or existing.title
            existing.selected_text = data.selected_text or existing.selected_text
            existing.description = data.description or existing.description
            db.commit()
            db.refresh(existing)
            return existing

        bm = Bookmark(
            user_id=user.id,
            book_id=data.book_id,
            page_number=data.page_number,
            title=data.title or f"Page {data.page_number}",
            selected_text=data.selected_text,
            description=data.description
        )
        db.add(bm)
        db.commit()
        db.refresh(bm)
        return bm

    @staticmethod
    def get_bookmarks(db: Session, user_id: int, book_id: Optional[int] = None) -> List[Bookmark]:
        query = db.query(Bookmark).filter(Bookmark.user_id == user_id)
        if book_id:
            query = query.filter(Bookmark.book_id == book_id)
        return query.order_by(Bookmark.page_number.asc()).all()

    @staticmethod
    def delete_bookmark(db: Session, user: User, bookmark_id: int) -> None:
        bm = db.query(Bookmark).filter(Bookmark.id == bookmark_id, Bookmark.user_id == user.id).first()
        if not bm:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bookmark not found.")
        db.delete(bm)
        db.commit()
