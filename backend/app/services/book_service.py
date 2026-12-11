import os
import uuid
import datetime
import logging
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_, desc, asc
from fastapi import UploadFile, HTTPException, status

from app.core.config import settings
from app.models.user import User
from app.models.book import Book, DocumentChunk
from app.models.reader import ReadingProgress
from app.models.learning import LearningActivity
from app.schemas.book import BookUpdate
from app.services.pdf_service import PDFService, PDFProcessingError

logger = logging.getLogger(__name__)


class BookService:
    @staticmethod
    def upload_and_process_book(
        db: Session,
        user: User,
        file: UploadFile
    ) -> Book:
        # Validate filename and extension
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only PDF (.pdf) documents are supported."
            )

        # Ensure upload directories exist
        pdf_dir = os.path.join(settings.UPLOAD_DIR, "pdfs")
        os.makedirs(pdf_dir, exist_ok=True)

        # Generate unique internal filename to prevent path traversal & collisions
        internal_filename = f"{uuid.uuid4().hex}_{datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S')}.pdf"
        file_path = os.path.join(pdf_dir, internal_filename)

        # Save uploaded stream to disk while checking file size
        max_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
        bytes_written = 0
        try:
            with open(file_path, "wb") as f:
                while chunk := file.file.read(1024 * 64):  # 64KB chunks
                    bytes_written += len(chunk)
                    if bytes_written > max_bytes:
                        raise HTTPException(
                            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                            detail=f"File exceeds maximum allowed size of {settings.MAX_UPLOAD_SIZE_MB}MB."
                        )
                    f.write(chunk)
        except HTTPException:
            if os.path.exists(file_path):
                os.remove(file_path)
            raise
        except Exception as e:
            if os.path.exists(file_path):
                os.remove(file_path)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to save file: {str(e)}"
            )

        # Process PDF metadata and extract text
        try:
            doc_info = PDFService.extract_document_info(file_path, settings.UPLOAD_DIR)
        except PDFProcessingError as pe:
            if os.path.exists(file_path):
                os.remove(file_path)
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Document processing error: {str(pe)}"
            )
        except Exception as e:
            if os.path.exists(file_path):
                os.remove(file_path)
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error processing PDF: {str(e)}"
            )

        # Determine title
        clean_title = doc_info["title"] or os.path.splitext(file.filename)[0].replace("_", " ").title()
        
        # Create Book model
        book = Book(
            user_id=user.id,
            title=clean_title,
            author=doc_info["author"],
            description=f"Uploaded PDF book with {doc_info['total_pages']} pages.",
            file_path=file_path,
            original_filename=file.filename,
            file_size=bytes_written,
            total_pages=doc_info["total_pages"],
            cover_image_path=doc_info["cover_image_filename"],
            category="General",
            tags="",
            is_favorite=False,
            reading_status="not_started",
            is_processed=True,
            processing_error=None if doc_info["has_extractable_text"] else "Notice: Scanned PDF or no extractable text found."
        )
        db.add(book)
        db.commit()
        db.refresh(book)

        # Save document chunks
        for chunk_data in doc_info["chunks"]:
            chunk = DocumentChunk(
                book_id=book.id,
                chunk_index=chunk_data["chunk_index"],
                page_number=chunk_data["page_number"],
                content=chunk_data["content"],
                token_count=chunk_data["token_count"]
            )
            db.add(chunk)

        # Initialize ReadingProgress
        progress = ReadingProgress(
            user_id=user.id,
            book_id=book.id,
            current_page=1,
            total_pages=max(1, book.total_pages),
            progress_percentage=0.0,
            status="not_started"
        )
        db.add(progress)

        # Record activity
        activity = LearningActivity(
            user_id=user.id,
            activity_type="upload",
            description=f"Uploaded book: {book.title}",
            entity_id=book.id
        )
        db.add(activity)

        db.commit()
        db.refresh(book)
        return book

    @staticmethod
    def get_books(
        db: Session,
        user_id: int,
        search: Optional[str] = None,
        status_filter: Optional[str] = None,
        category: Optional[str] = None,
        favorite_only: Optional[bool] = None,
        sort_by: str = "last_opened",
        sort_order: str = "desc"
    ) -> List[Book]:
        query = db.query(Book).filter(Book.user_id == user_id)

        if search:
            search_term = f"%{search.strip()}%"
            query = query.filter(
                or_(
                    Book.title.ilike(search_term),
                    Book.author.ilike(search_term),
                    Book.tags.ilike(search_term),
                    Book.category.ilike(search_term)
                )
            )

        if status_filter:
            query = query.filter(Book.reading_status == status_filter)

        if category and category != "All":
            query = query.filter(Book.category == category)

        if favorite_only:
            query = query.filter(Book.is_favorite == True)

        # Sorting
        if sort_by == "title":
            order_col = Book.title
        elif sort_by == "created_at":
            order_col = Book.created_at
        else:
            order_col = Book.last_opened_at

        query = query.order_by(desc(order_col) if sort_order == "desc" else asc(order_col))
        return query.all()

    @staticmethod
    def get_book_by_id(db: Session, book_id: int, user_id: int) -> Book:
        book = db.query(Book).filter(Book.id == book_id, Book.user_id == user_id).first()
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book not found or access unauthorized."
            )
        return book

    @staticmethod
    def update_book(db: Session, book_id: int, user_id: int, data: BookUpdate) -> Book:
        book = BookService.get_book_by_id(db, book_id, user_id)
        
        if data.title is not None:
            book.title = data.title.strip()
        if data.author is not None:
            book.author = data.author.strip()
        if data.description is not None:
            book.description = data.description
        if data.category is not None:
            book.category = data.category
        if data.tags is not None:
            book.tags = data.tags
        if data.is_favorite is not None:
            book.is_favorite = data.is_favorite
        if data.reading_status is not None:
            book.reading_status = data.reading_status
            if book.reading_progress:
                book.reading_progress.status = data.reading_status

        db.commit()
        db.refresh(book)
        return book

    @staticmethod
    def delete_book(db: Session, book_id: int, user_id: int) -> None:
        book = BookService.get_book_by_id(db, book_id, user_id)
        
        # Safe cleanup of files
        try:
            if book.file_path and os.path.exists(book.file_path):
                os.remove(book.file_path)
            if book.cover_image_path:
                cover_full = os.path.join(settings.UPLOAD_DIR, "covers", book.cover_image_path)
                if os.path.exists(cover_full):
                    os.remove(cover_full)
        except Exception as e:
            logger.warning(f"Error deleting physical book files: {e}")

        db.delete(book)
        db.commit()

    @staticmethod
    def touch_book_opened(db: Session, book_id: int, user_id: int) -> None:
        book = db.query(Book).filter(Book.id == book_id, Book.user_id == user_id).first()
        if book:
            book.last_opened_at = datetime.datetime.utcnow()
            if book.reading_status == "not_started":
                book.reading_status = "reading"
                if book.reading_progress:
                    book.reading_progress.status = "reading"
            db.commit()
