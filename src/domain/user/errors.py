# src/domain/user/errors.py
class UserDomainError(Exception):
    pass


class UserAlreadyBlocked(UserDomainError):
    pass


class UserIsDeleted(UserDomainError):
    pass


class InvalidUserState(UserDomainError):
    pass