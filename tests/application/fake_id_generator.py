# tests/application/fake_id_generator.py
from src.application.ports.id_generator import UserIdGenerator
from src.domain.user.value_objects import UserId


class FakeUserIdGenerator(UserIdGenerator):
    def generate(self) -> UserId:
        return UserId("fixed-id")