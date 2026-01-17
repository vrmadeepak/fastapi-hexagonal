# tests/domain/test_user_entity.py
import pytest

from src.domain.user.entity import User
from src.domain.user.enums import UserStatus
from src.domain.user.value_objects import UserId, MobileNumber
from src.domain.user.errors import UserAlreadyBlocked, UserIsDeleted


def create_active_user():
    return User(
        user_id=UserId("u1"),
        mobile=MobileNumber("9876543210"),
        status=UserStatus.ACTIVE,
    )


def test_user_can_be_blocked():
    user = create_active_user()
    user.block()
    assert user.status == UserStatus.BLOCKED


def test_blocking_already_blocked_user_raises():
    user = create_active_user()
    user.block()
    with pytest.raises(UserAlreadyBlocked):
        user.block()


def test_blocking_deleted_user_raises():
    user = create_active_user()
    user.status = UserStatus.DELETED
    with pytest.raises(UserIsDeleted):
        user.block()