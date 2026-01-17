# src/bootstrap.py
from sqlalchemy.orm import Session

from src.application.services.create_user import CreateUserService
from src.application.services.get_user import GetUserService
from src.adapters.persistence.repositories import SqlAlchemyUserRepository
from src.adapters.http.id_generator import UUIDUserIdGenerator


def get_create_user_service(db: Session) -> CreateUserService:
    repo = SqlAlchemyUserRepository(db)
    id_gen = UUIDUserIdGenerator()
    return CreateUserService(repo, id_gen)


def get_get_user_service(db: Session) -> GetUserService:
    repo = SqlAlchemyUserRepository(db)
    return GetUserService(repo)