from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.adapters.http.dependencies import get_db
from src.bootstrap import (
    get_create_user_service,
    get_get_user_service,
)

router = APIRouter(prefix="/users", tags=["users"])


@router.post("")
def create_user(mobile: str, db: Session = Depends(get_db)):
    service = get_create_user_service(db)
    user = service.execute(mobile)
    return {
        "user_id": str(user.user_id),
        "mobile": str(user.mobile),
        "status": user.status,
    }