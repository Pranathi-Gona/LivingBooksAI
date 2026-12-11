from typing import List, Optional
from fastapi import APIRouter, Depends, UploadFile, File, Query, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.book import BookResponse, BookUpdate, BookListResponse
from app.services.book_service import BookService

router = APIRouter(prefix="/books", tags=["Books"])


@router.post("/upload", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
def upload_book(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    book = BookService.upload_and_process_book(db, current_user, file)
    return BookResponse(
        id=book.id,
        user_id=book.user_id,
        title=book.title,
        author=book.author,
        description=book.description,
        original_filename=book.original_filename,
        file_size=book.file_size,
        total_pages=book.total_pages,
        cover_image_path=book.cover_image_path,
        category=book.category,
        tags=book.tags,
        is_favorite=book.is_favorite,
        reading_status=book.reading_status,
        is_processed=book.is_processed,
        processing_error=book.processing_error,
        created_at=book.created_at,
        last_opened_at=book.last_opened_at,
        current_page=1,
        progress_percentage=0.0
    )


@router.get("", response_model=BookListResponse)
def list_books(
    search: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    favorite: Optional[bool] = Query(None),
    sort_by: str = Query("last_opened", pattern="^(last_opened|title|created_at)$"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$"),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    books = BookService.get_books(
        db,
        current_user.id,
        search=search,
        status_filter=status,
        category=category,
        favorite_only=favorite,
        sort_by=sort_by,
        sort_order=sort_order
    )
    result = []
    for b in books:
        cur_p = b.reading_progress.current_page if b.reading_progress else 1
        pct = b.reading_progress.progress_percentage if b.reading_progress else 0.0
        result.append(
            BookResponse(
                id=b.id,
                user_id=b.user_id,
                title=b.title,
                author=b.author,
                description=b.description,
                original_filename=b.original_filename,
                file_size=b.file_size,
                total_pages=b.total_pages,
                cover_image_path=b.cover_image_path,
                category=b.category,
                tags=b.tags,
                is_favorite=b.is_favorite,
                reading_status=b.reading_status,
                is_processed=b.is_processed,
                processing_error=b.processing_error,
                created_at=b.created_at,
                last_opened_at=b.last_opened_at,
                current_page=cur_p,
                progress_percentage=pct
            )
        )
    return BookListResponse(total=len(result), books=result)


@router.get("/{book_id}", response_model=BookResponse)
def get_book(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    b = BookService.get_book_by_id(db, book_id, current_user.id)
    cur_p = b.reading_progress.current_page if b.reading_progress else 1
    pct = b.reading_progress.progress_percentage if b.reading_progress else 0.0
    return BookResponse(
        id=b.id,
        user_id=b.user_id,
        title=b.title,
        author=b.author,
        description=b.description,
        original_filename=b.original_filename,
        file_size=b.file_size,
        total_pages=b.total_pages,
        cover_image_path=b.cover_image_path,
        category=b.category,
        tags=b.tags,
        is_favorite=b.is_favorite,
        reading_status=b.reading_status,
        is_processed=b.is_processed,
        processing_error=b.processing_error,
        created_at=b.created_at,
        last_opened_at=b.last_opened_at,
        current_page=cur_p,
        progress_percentage=pct
    )


@router.put("/{book_id}", response_model=BookResponse)
def update_book(
    book_id: int,
    data: BookUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    b = BookService.update_book(db, book_id, current_user.id, data)
    cur_p = b.reading_progress.current_page if b.reading_progress else 1
    pct = b.reading_progress.progress_percentage if b.reading_progress else 0.0
    return BookResponse(
        id=b.id,
        user_id=b.user_id,
        title=b.title,
        author=b.author,
        description=b.description,
        original_filename=b.original_filename,
        file_size=b.file_size,
        total_pages=b.total_pages,
        cover_image_path=b.cover_image_path,
        category=b.category,
        tags=b.tags,
        is_favorite=b.is_favorite,
        reading_status=b.reading_status,
        is_processed=b.is_processed,
        processing_error=b.processing_error,
        created_at=b.created_at,
        last_opened_at=b.last_opened_at,
        current_page=cur_p,
        progress_percentage=pct
    )


@router.post("/{book_id}/toggle-favorite", response_model=BookResponse)
def toggle_favorite(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    b = BookService.get_book_by_id(db, book_id, current_user.id)
    b.is_favorite = not b.is_favorite
    db.commit()
    db.refresh(b)
    cur_p = b.reading_progress.current_page if b.reading_progress else 1
    pct = b.reading_progress.progress_percentage if b.reading_progress else 0.0
    return BookResponse(
        id=b.id,
        user_id=b.user_id,
        title=b.title,
        author=b.author,
        description=b.description,
        original_filename=b.original_filename,
        file_size=b.file_size,
        total_pages=b.total_pages,
        cover_image_path=b.cover_image_path,
        category=b.category,
        tags=b.tags,
        is_favorite=b.is_favorite,
        reading_status=b.reading_status,
        is_processed=b.is_processed,
        processing_error=b.processing_error,
        created_at=b.created_at,
        last_opened_at=b.last_opened_at,
        current_page=cur_p,
        progress_percentage=pct
    )


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(
    book_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    BookService.delete_book(db, book_id, current_user.id)
    return None
