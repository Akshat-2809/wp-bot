from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.services.flow_engine import process_message

router = APIRouter()

class IncomingMessage(BaseModel):
    phone: str
    message: str

@router.post("/webhook")
def webhook(data: IncomingMessage):

    db: Session = SessionLocal()

    response = process_message(
        db=db,
        phone=data.phone,
        message=data.message
    )

    return response