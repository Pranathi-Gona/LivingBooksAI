import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field


class FlashcardGenerateRequest(BaseModel):
    book_id: int
    count: int = Field(5, ge=3, le=20)
    topic_or_chapter: Optional[str] = None


class FlashcardCreate(BaseModel):
    book_id: int
    front: str = Field(..., min_length=1)
    back: str = Field(..., min_length=1)
    source_page: Optional[int] = None


class FlashcardUpdate(BaseModel):
    front: Optional[str] = Field(None, min_length=1)
    back: Optional[str] = Field(None, min_length=1)
    source_page: Optional[int] = None
    review_status: Optional[str] = Field(None, pattern="^(new|known|needs_revision)$")


class FlashcardStatusUpdate(BaseModel):
    review_status: str = Field(..., pattern="^(new|known|needs_revision)$")


class FlashcardResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    book_id: int
    front: str
    back: str
    source_page: Optional[int] = None
    review_status: str
    last_reviewed_at: Optional[datetime.datetime] = None
    created_at: datetime.datetime
    book_title: Optional[str] = None
