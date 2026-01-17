# src/application/ports/id_generator.py
from typing import Protocol
from src.domain.user.value_objects import UserId


class UserIdGenerator(Protocol):
    def generate(self) -> UserId:
        ...