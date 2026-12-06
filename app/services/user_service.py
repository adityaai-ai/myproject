from app.schemas.user import User, UserCreate


class UserService:
    def __init__(self) -> None:
        self._users: list[User] = []

    def list_users(self) -> list[User]:
        return self._users

    def create_user(self, payload: UserCreate) -> User:
        user = User(id=len(self._users) + 1, **payload.model_dump())
        self._users.append(user)
        return user


user_service = UserService()
