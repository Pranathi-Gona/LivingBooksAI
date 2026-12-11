import os
import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.core.config import settings
from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.book import Book, DocumentChunk
from app.models.reader import ReadingProgress, ReadingSession
from app.schemas.reader import ProgressUpdate, ProgressResponse, ReadingSessionCreate
from app.services.book_service import BookService

router = APIRouter(prefix="/reader", tags=["Reader"])


@router.get("/books/{book_id}/pdf")
def stream_book_pdf(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Securely stream PDF file only to the verified book owner."""
    book = BookService.get_book_by_id(db, book_id, current_user.id)
    if not os.path.exists(book.file_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="The requested PDF file was not found on server storage."
        )

    # Touch last opened
    BookService.touch_book_opened(db, book_id, current_user.id)

    return FileResponse(
        path=book.file_path,
        media_type="application/pdf",
        filename=book.original_filename
    )


@router.get("/books/{book_id}/cover")
def get_book_cover(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve the generated cover thumbnail if present."""
    book = BookService.get_book_by_id(db, book_id, current_user.id)
    if not book.cover_image_path:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No cover image available.")

    cover_file = os.path.join(settings.UPLOAD_DIR, "covers", book.cover_image_path)
    if not os.path.exists(cover_file):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cover image file missing.")

    return FileResponse(path=cover_file, media_type="image/png")


@router.get("/books/{book_id}/text")
def get_book_extracted_text(
    book_id: int,
    page: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve extracted text chunks for in-reader searching and text inspector."""
    book = BookService.get_book_by_id(db, book_id, current_user.id)
    query = db.query(DocumentChunk).filter(DocumentChunk.book_id == book.id)
    if page is not None:
        query = query.filter(DocumentChunk.page_number == page)
    chunks = query.order_by(DocumentChunk.chunk_index.asc()).all()

    return [
        {
            "chunk_index": c.chunk_index,
            "page_number": c.page_number,
            "content": c.content,
            "token_count": c.token_count
        }
        for c in chunks
    ]


@router.get("/books/{book_id}/progress", response_model=ProgressResponse)
def get_reading_progress(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    book = BookService.get_book_by_id(db, book_id, current_user.id)
    progress = db.query(ReadingProgress).filter(
        ReadingProgress.book_id == book.id,
        ReadingProgress.user_id == current_user.id
    ).first()

    if not progress:
        progress = ReadingProgress(
            user_id=current_user.id,
            book_id=book.id,
            current_page=1,
            total_pages=max(1, book.total_pages),
            progress_percentage=0.0,
            status="not_started"
        )
        db.add(progress)
        db.commit()
        db.refresh(progress)

    return ProgressResponse(
        book_id=book.id,
        current_page=progress.current_page,
        total_pages=progress.total_pages,
        progress_percentage=progress.progress_percentage,
        status=progress.status,
        last_read_at=progress.last_read_at
    )


@router.put("/books/{book_id}/progress", response_model=ProgressResponse)
def update_reading_progress(
    book_id: int,
    data: ProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    book = BookService.get_book_by_id(db, book_id, current_user.id)
    progress = db.query(ReadingProgress).filter(
        ReadingProgress.book_id == book.id,
        ReadingProgress.user_id == current_user.id
    ).first()

    total_pages = data.total_pages or book.total_pages or 1
    current_page = min(data.current_page, total_pages)
    pct = round((current_page / max(1, total_pages)) * 100, 1)

    status_val = data.status or ("completed" if current_page >= total_pages else "reading")

    if not progress:
        progress = ReadingProgress(
            user_id=current_user.id,
            book_id=book.id,
            current_page=current_page,
            total_pages=total_pages,
            progress_percentage=pct,
            status=status_val
        )
        db.add(progress)
    else:
        progress.current_page = current_page
        progress.total_pages = total_pages
        progress.progress_percentage = pct
        progress.status = status_val
        progress.last_read_at = datetime.datetime.utcnow()

    # Sync status to book
    book.reading_status = status_val
    book.last_opened_at = datetime.datetime.utcnow()

    db.commit()
    db.refresh(progress)

    return ProgressResponse(
        book_id=book.id,
        current_page=progress.current_page,
        total_pages=progress.total_pages,
        progress_percentage=progress.progress_percentage,
        status=progress.status,
        last_read_at=progress.last_read_at
    )


@router.post("/books/{book_id}/session")
def record_reading_session(
    book_id: int,
    data: ReadingSessionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    book = BookService.get_book_by_id(db, book_id, current_user.id)
    session_rec = ReadingSession(
        user_id=current_user.id,
        book_id=book.id,
        duration_seconds=data.duration_seconds,
        pages_read=data.pages_read,
        session_date=datetime.date.today()
    )
    db.add(session_rec)
    db.commit()
    return {"message": "Reading session logged successfully."}
