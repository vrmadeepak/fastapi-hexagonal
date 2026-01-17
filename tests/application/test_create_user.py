# tests/application/test_create_user.py
from src.application.services.create_user import CreateUserService
from tests.application.fakes import InMemoryUserRepository
from tests.application.fake_id_generator import FakeUserIdGenerator


def test_create_user_success():
    repo = InMemoryUserRepository()
    id_gen = FakeUserIdGenerator()
    service = CreateUserService(repo, id_gen)

    user = service.execute("9876543210")

    assert str(user.user_id) == "fixed-id"
    assert str(user.mobile) == "9876543210"


def test_create_user_is_idempotent():
    repo = InMemoryUserRepository()
    id_gen = FakeUserIdGenerator()
    service = CreateUserService(repo, id_gen)

    user1 = service.execute("9876543210")
    user2 = service.execute("9876543210")

    assert user1 is user2