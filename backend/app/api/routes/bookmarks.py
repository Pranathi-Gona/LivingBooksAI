from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.reader import BookmarkCreate, BookmarkResponse
from app.services.bookmarks_service import BookmarksService

router = APIRouter(prefix="/bookmarks", tags=["Bookmarks"])


@router.post("", response_model=BookmarkResponse, status_code=status.HTTP_201_CREATED)
def create_bookmark(
    data: BookmarkCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    bm = BookmarksService.create_bookmark(db, current_user, data)
    return BookmarkResponse(
        id=bm.id,
        user_id=bm.user_id,
        book_id=bm.book_id,
        page_number=bm.page_number,
        title=bm.title,
        selected_text=bm.selected_text,
        description=bm.description,
        created_at=bm.created_at,
        book_title=bm.book.title if bm.book else None
    )


@router.get("", response_model=List[BookmarkResponse])
def list_bookmarks(
    book_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    bookmarks = BookmarksService.get_bookmarks(db, current_user.id, book_id)
    return [
        BookmarkResponse(
            id=bm.id,
            user_id=bm.user_id,
            book_id=bm.book_id,
            page_number=bm.page_number,
            title=bm.title,
            selected_text=bm.selected_text,
            description=bm.description,
            created_at=bm.created_at,
            book_title=bm.book.title if bm.book else None
        )
        for bm in bookmarks
    ]


@router.delete("/{bookmark_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_bookmark(
    bookmark_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    BookmarksService.delete_bookmark(db, current_user, bookmark_id)
    return None
