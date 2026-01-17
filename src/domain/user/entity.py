# src/domain/user/entity.py
from src.domain.user.enums import UserStatus, RiskLevel
from src.domain.user.errors import (
    UserAlreadyBlocked,
    UserIsDeleted,
)
from src.domain.user.value_objects import UserId, MobileNumber


class User:
    def __init__(
        self,
        user_id: UserId,
        mobile: MobileNumber,
        status: UserStatus = UserStatus.ACTIVE,
        risk_level: RiskLevel = RiskLevel.LOW,
        is_kyc_completed: bool = False,
    ):
        self.user_id = user_id
        self.mobile = mobile
        self.status = status
        self.risk_level = risk_level
        self.is_kyc_completed = is_kyc_completed

    def block(self):
        if self.status == UserStatus.DELETED:
            raise UserIsDeleted()

        if self.status == UserStatus.BLOCKED:
            raise UserAlreadyBlocked()

        self.status = UserStatus.BLOCKED

    def mark_kyc_completed(self):
        if self.status != UserStatus.ACTIVE:
            raise UserIsDeleted()
        self.is_kyc_completed = True