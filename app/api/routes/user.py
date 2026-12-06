from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import User, UserCreate
from app.services import user_service


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[User])
def list_users(db: Session = Depends(get_db)) -> list[User]:
    return user_service.list_users(db)


@router.post("/", response_model=User, status_code=201)
def create_user(payload: UserCreate, db: Session = Depends(get_db)) -> User:
    return user_service.create_user(db, payload)
