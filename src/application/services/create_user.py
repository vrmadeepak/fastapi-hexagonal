# src/application/services/create_user.py
from src.application.ports.repositories import UserRepository
from src.application.ports.id_generator import UserIdGenerator
from src.domain.user.entity import User
from src.domain.user.value_objects import MobileNumber
from src.domain.user.errors import InvalidUserState


class CreateUserService:
    def __init__(
        self,
        user_repository: UserRepository,
        id_generator: UserIdGenerator,
    ):
        self.user_repository = user_repository
        self.id_generator = id_generator

    def execute(self, mobile: str) -> User:
        mobile_vo = MobileNumber(mobile)

        existing_user = self.user_repository.get_by_mobile(mobile_vo)
        if existing_user:
            return existing_user  # idempotent behavior

        user = User(
            user_id=self.id_generator.generate(),
            mobile=mobile_vo,
        )

        self.user_repository.save(user)
        return user