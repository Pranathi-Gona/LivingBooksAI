from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.learning import UserPreference
from app.schemas.settings import PreferenceResponse, PreferenceUpdate

router = APIRouter(prefix="/settings", tags=["User Settings"])


@router.get("/preferences", response_model=PreferenceResponse)
def get_user_preferences(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    pref = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    if not pref:
        pref = UserPreference(
            user_id=current_user.id,
            reader_font_size="medium",
            reader_theme="light",
            preferred_summary_type="full",
            daily_reading_goal_minutes=20
        )
        db.add(pref)
        db.commit()
        db.refresh(pref)

    return PreferenceResponse(
        reader_font_size=pref.reader_font_size,
        reader_theme=pref.reader_theme,
        preferred_summary_type=pref.preferred_summary_type,
        daily_reading_goal_minutes=pref.daily_reading_goal_minutes
    )


@router.put("/preferences", response_model=PreferenceResponse)
def update_user_preferences(
    data: PreferenceUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    pref = db.query(UserPreference).filter(UserPreference.user_id == current_user.id).first()
    if not pref:
        pref = UserPreference(user_id=current_user.id)
        db.add(pref)

    if data.reader_font_size is not None:
        pref.reader_font_size = data.reader_font_size
    if data.reader_theme is not None:
        pref.reader_theme = data.reader_theme
    if data.preferred_summary_type is not None:
        pref.preferred_summary_type = data.preferred_summary_type
    if data.daily_reading_goal_minutes is not None:
        pref.daily_reading_goal_minutes = data.daily_reading_goal_minutes

    db.commit()
    db.refresh(pref)

    return PreferenceResponse(
        reader_font_size=pref.reader_font_size,
        reader_theme=pref.reader_theme,
        preferred_summary_type=pref.preferred_summary_type,
        daily_reading_goal_minutes=pref.daily_reading_goal_minutes
    )
