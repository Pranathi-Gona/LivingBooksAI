import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel, ConfigDict, Field


class QuizGenerateRequest(BaseModel):
    book_id: int
    difficulty: str = Field("medium", pattern="^(easy|medium|hard)$")
    num_questions: int = Field(5, ge=3, le=15)
    topic_or_chapter: Optional[str] = None


class QuizQuestionPublicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    question_text: str
    question_type: str
    options: List[str]
    source_page: Optional[int] = None


class QuizQuestionReviewResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    question_text: str
    question_type: str
    options: List[str]
    correct_option_index: int
    explanation: Optional[str] = None
    source_page: Optional[int] = None


class QuizPublicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    book_id: int
    title: str
    difficulty: str
    topic_or_chapter: Optional[str] = None
    created_at: datetime.datetime
    book_title: Optional[str] = None
    questions: List[QuizQuestionPublicResponse] = []


class QuizSubmitRequest(BaseModel):
    # Mapping of question_id -> selected_option_index
    answers: Dict[int, int]


class QuizResultResponse(BaseModel):
    attempt_id: int
    quiz_id: int
    score: int
    total_questions: int
    percentage: float
    completed_at: datetime.datetime
    questions: List[QuizQuestionReviewResponse]
    user_answers: Dict[int, int]


class QuizHistoryItem(BaseModel):
    attempt_id: int
    quiz_id: int
    quiz_title: str
    book_title: Optional[str] = None
    score: int
    total_questions: int
    percentage: float
    completed_at: datetime.datetime
