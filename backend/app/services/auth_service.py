from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.learning import UserPreference
from app.schemas.auth import UserRegister, UserLogin, PasswordChange, UserProfileUpdate
from app.core.security import hash_password, verify_password, create_access_token


class AuthService:
    @staticmethod
    def register_user(db: Session, data: UserRegister) -> User:
        # Validate password confirmation
        if data.password != data.confirm_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Passwords do not match."
            )
        
        # Check email uniqueness
        existing = db.query(User).filter(User.email == data.email.lower()).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="An account with this email address already exists."
            )

        hashed = hash_password(data.password)
        new_user = User(
            email=data.email.lower(),
            full_name=data.full_name.strip(),
            hashed_password=hashed,
            is_active=True
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # Create default user preference
        pref = UserPreference(
            user_id=new_user.id,
            reader_font_size="medium",
            reader_theme="light",
            preferred_summary_type="full",
            daily_reading_goal_minutes=20
        )
        db.add(pref)
        db.commit()

        return new_user

    @staticmethod
    def authenticate_user(db: Session, data: UserLogin) -> User:
        user = db.query(User).filter(User.email == data.email.lower()).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password."
            )
        if not verify_password(data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password."
            )
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="This user account has been disabled."
            )
        return user

    @staticmethod
    def change_password(db: Session, user: User, data: PasswordChange) -> None:
        if data.new_password != data.confirm_new_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="New passwords do not match."
            )
        if not verify_password(data.old_password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Current password is incorrect."
            )
        user.hashed_password = hash_password(data.new_password)
        db.commit()

    @staticmethod
    def update_profile(db: Session, user: User, data: UserProfileUpdate) -> User:
        user.full_name = data.full_name.strip()
        db.commit()
        db.refresh(user)
        return user
