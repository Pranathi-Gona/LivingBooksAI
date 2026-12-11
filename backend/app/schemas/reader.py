import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field


class ProgressUpdate(BaseModel):
    current_page: int = Field(..., ge=1)
    total_pages: Optional[int] = Field(None, ge=1)
    status: Optional[str] = Field(None, pattern="^(not_started|reading|completed)$")


class ProgressResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    book_id: int
    current_page: int
    total_pages: int
    progress_percentage: float
    status: str
    last_read_at: datetime.datetime


class ReadingSessionCreate(BaseModel):
    book_id: int
    duration_seconds: int = Field(..., ge=0)
    pages_read: int = Field(0, ge=0)


class BookmarkCreate(BaseModel):
    book_id: int
    page_number: int = Field(..., ge=1)
    title: Optional[str] = Field("Bookmark", max_length=255)
    selected_text: Optional[str] = None
    description: Optional[str] = None


class BookmarkResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    book_id: int
    page_number: int
    title: str
    selected_text: Optional[str] = None
    description: Optional[str] = None
    created_at: datetime.datetime
    book_title: Optional[str] = None


class NoteCreate(BaseModel):
    book_id: Optional[int] = None
    page_number: Optional[int] = None
    title: str = Field(..., min_length=1, max_length=255)
    content: str = Field(..., min_length=1)
    color: Optional[str] = "yellow"


class NoteUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    content: Optional[str] = Field(None, min_length=1)
    color: Optional[str] = None
    page_number: Optional[int] = None


class NoteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    book_id: Optional[int] = None
    page_number: Optional[int] = None
    title: str
    content: str
    color: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    book_title: Optional[str] = None
