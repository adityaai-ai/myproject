from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import UserModel
from app.schemas.user import User, UserCreate


def list_users(db: Session) -> list[UserModel]:
    return list(db.scalars(select(UserModel).order_by(UserModel.id.desc())))


def create_user(db: Session, payload: UserCreate) -> UserModel:
    user = UserModel(**payload.model_dump())
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="A user with this email already exists") from None
    db.refresh(user)
    return user

