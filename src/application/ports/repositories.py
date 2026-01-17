# src/application/ports/repositories.py
from typing import Protocol, Optional
from src.domain.user.entity import User
from src.domain.user.value_objects import UserId, MobileNumber


class UserRepository(Protocol):
    def get_by_id(self, user_id: UserId) -> Optional[User]:
        ...

    def get_by_mobile(self, mobile: MobileNumber) -> Optional[User]:
        ...

    def save(self, user: User) -> None:
        ...