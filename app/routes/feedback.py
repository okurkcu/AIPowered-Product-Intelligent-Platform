from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models.feedback import Feedback

router = APIRouter(
    prefix="/feedback",
    tags=["Feedback"]
)


@router.post("/")
def create_feedback(text: str, db: Session = Depends(get_db)):
    feedback = Feedback(text=text)
    db.add(feedback)
    db.commit()
    db.refresh(feedback)
    return feedback
