from fastapi import APIRouter

from app.schemas.user import User, UserCreate
from app.services.user_service import user_service


router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[User])
def list_users() -> list[User]:
    return user_service.list_users()


@router.post("/", response_model=User, status_code=201)
def create_user(payload: UserCreate) -> User:
    return user_service.create_user(payload)
