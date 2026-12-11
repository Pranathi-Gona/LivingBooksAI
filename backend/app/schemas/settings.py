from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field


class PreferenceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    reader_font_size: str
    reader_theme: str
    preferred_summary_type: str
    daily_reading_goal_minutes: int


class PreferenceUpdate(BaseModel):
    reader_font_size: Optional[str] = Field(None, pattern="^(small|medium|large)$")
    reader_theme: Optional[str] = Field(None, pattern="^(light|sepia|dark)$")
    preferred_summary_type: Optional[str] = Field(None, pattern="^(full|chapter|selected|bullets|key_takeaways)$")
    daily_reading_goal_minutes: Optional[int] = Field(None, ge=1, le=300)


class GlobalSearchResultItem(BaseModel):
    id: int
    type: str  # book, note, summary, flashcard, bookmark
    title: str
    snippet: str
    target_id: int
    book_id: Optional[int] = None
    page_number: Optional[int] = None


class GlobalSearchResponse(BaseModel):
    query: str
    results: List[GlobalSearchResultItem]
