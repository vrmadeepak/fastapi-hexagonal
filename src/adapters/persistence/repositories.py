# src/adapters/persistence/repositories.py
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.application.ports.repositories import UserRepository
from src.domain.user.value_objects import UserId, MobileNumber
from src.domain.user.entity import User
from src.adapters.persistence.models import UserModel
from src.adapters.persistence.mappers import to_domain, to_model


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: UserId) -> User | None:
        stmt = select(UserModel).where(UserModel.user_id == str(user_id))
        result = self.db.execute(stmt).scalar_one_or_none()
        return to_domain(result) if result else None

    def get_by_mobile(self, mobile: MobileNumber) -> User | None:
        stmt = select(UserModel).where(UserModel.mobile == str(mobile))
        result = self.db.execute(stmt).scalar_one_or_none()
        return to_domain(result) if result else None

    def save(self, user: User) -> None:
        model = to_model(user)
        self.db.merge(model)
        self.db.commit()