# src/adapters/persistence/models.py
from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class UserModel(Base):
    __tablename__ = "users"

    user_id = Column(String, primary_key=True, index=True)
    mobile = Column(String, unique=True, index=True, nullable=False)
    status = Column(String, nullable=False)
    risk_level = Column(String, nullable=False)
    is_kyc_completed = Column(Boolean, default=False)