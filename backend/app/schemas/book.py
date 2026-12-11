import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field


class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    author: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    category: Optional[str] = Field(None, max_length=100)
    tags: Optional[str] = Field(None, max_length=255)
    is_favorite: Optional[bool] = None
    reading_status: Optional[str] = Field(None, pattern="^(not_started|reading|completed)$")


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    title: str
    author: str
    description: Optional[str] = None
    original_filename: str
    file_size: int
    total_pages: int
    cover_image_path: Optional[str] = None
    category: str
    tags: str
    is_favorite: bool
    reading_status: str
    is_processed: bool
    processing_error: Optional[str] = None
    created_at: datetime.datetime
    last_opened_at: datetime.datetime
    current_page: int = 1
    progress_percentage: float = 0.0


class BookListResponse(BaseModel):
    total: int
    books: List[BookResponse]
