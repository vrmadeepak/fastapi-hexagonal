# src/adapters/http/id_generator.py
import uuid
from src.application.ports.id_generator import UserIdGenerator
from src.domain.user.value_objects import UserId


class UUIDUserIdGenerator(UserIdGenerator):
    def generate(self) -> UserId:
        return UserId(str(uuid.uuid4()))