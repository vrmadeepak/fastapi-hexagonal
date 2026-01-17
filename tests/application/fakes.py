# tests/application/fakes.py
from src.application.ports.repositories import UserRepository
from src.domain.user.value_objects import UserId, MobileNumber
from src.domain.user.entity import User


class InMemoryUserRepository(UserRepository):
    def __init__(self):
        self.users_by_id = {}
        self.users_by_mobile = {}

    def get_by_id(self, user_id: UserId):
        return self.users_by_id.get(str(user_id))

    def get_by_mobile(self, mobile: MobileNumber):
        return self.users_by_mobile.get(str(mobile))

    def save(self, user: User):
        self.users_by_id[str(user.user_id)] = user
        self.users_by_mobile[str(user.mobile)] = user