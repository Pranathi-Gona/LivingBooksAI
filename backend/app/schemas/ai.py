import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field


class SummaryGenerateRequest(BaseModel):
    book_id: int
    summary_type: str = Field("full", pattern="^(full|chapter|selected|bullets|key_takeaways)$")
    chapter_or_page_range: Optional[str] = None
    custom_instructions: Optional[str] = None


class SummaryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    book_id: int
    title: str
    summary_type: str
    content: str
    source_chapter_or_page: Optional[str] = None
    created_at: datetime.datetime
    book_title: Optional[str] = None


class ExplainRequest(BaseModel):
    book_id: Optional[int] = None
    text: str = Field(..., min_length=2)
    explanation_type: str = Field("simple", pattern="^(simple|detailed|example|step_by_step|points)$")
    page_number: Optional[int] = None


class ExplainResponse(BaseModel):
    concept_text: str
    explanation: str
    explanation_type: str
    book_id: Optional[int] = None
    page_number: Optional[int] = None


class ConversationCreate(BaseModel):
    book_id: int
    title: Optional[str] = "Book Discussion"


class MessageSend(BaseModel):
    content: str = Field(..., min_length=1)


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    conversation_id: int
    sender: str
    content: str
    source_pages: Optional[str] = None
    created_at: datetime.datetime


class ConversationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    book_id: int
    title: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    book_title: Optional[str] = None
    messages: List[MessageResponse] = []
