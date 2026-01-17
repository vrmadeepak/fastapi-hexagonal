# src/adapters/persistence/mappers.py
from src.domain.user.entity import User
from src.domain.user.enums import UserStatus, RiskLevel
from src.domain.user.value_objects import UserId, MobileNumber
from src.adapters.persistence.models import UserModel


def to_domain(model: UserModel) -> User:
    return User(
        user_id=UserId(model.user_id),
        mobile=MobileNumber(model.mobile),
        status=UserStatus(model.status),
        risk_level=RiskLevel(model.risk_level),
        is_kyc_completed=model.is_kyc_completed,
    )


def to_model(user: User) -> UserModel:
    return UserModel(
        user_id=str(user.user_id),
        mobile=str(user.mobile),
        status=user.status.value,
        risk_level=user.risk_level.value,
        is_kyc_completed=user.is_kyc_completed,
    )