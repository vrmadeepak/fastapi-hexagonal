# src/domain/user/value_objects.py
import re


class UserId:
    def __init__(self, value: str):
        if not value:
            raise ValueError("user_id cannot be empty")
        self.value = value

    def __str__(self):
        return self.value


class MobileNumber:
    _pattern = re.compile(r"^[6-9]\d{9}$")

    def __init__(self, value: str):
        if not self._pattern.match(value):
            raise ValueError("invalid mobile number")
        self.value = value

    def __str__(self):
        return self.value