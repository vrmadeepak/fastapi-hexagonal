# src/application/services/get_user.py
from src.application.ports.repositories import UserRepository
from src.domain.user.value_objects import UserId
from src.domain.user.entity import User


class GetUserService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    def execute(self, user_id: str) -> User | None:
        return self.user_repository.get_by_id(UserId(user_id))