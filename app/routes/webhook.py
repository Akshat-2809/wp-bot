from fastapi import APIRouter, Request
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.services.flow_engine import process_message

router = APIRouter()

VERIFY_TOKEN = "my_verify_token"

class IncomingMessage(BaseModel):
    phone: str
    message: str

# META WEBHOOK VERIFICATION

@router.get("/webhook")
async def verify_webhook(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return int(challenge)

    return {"message": "Webhook endpoint working"}

# POSTMAN + WHATSAPP MESSAGE HANDLER

@router.post("/webhook")
async def webhook(request: Request):
    body = await request.json()

    print("INCOMING:", body)

    # POSTMAN TESTING FORMAT
    if "phone" in body and "message" in body:

        db: Session = SessionLocal()

        response = process_message(
            db=db,
            phone=body["phone"],
            message=body["message"]
        )

        return response

    # META WHATSAPP FORMAT
    try:

        entry = body["entry"][0]
        changes = entry["changes"][0]
        value = changes["value"]
        messages = value.get("messages")

        if not messages:
            return {"status": "no message"}

        message = messages[0]

        phone = message["from"]
        text = message["text"]["body"]

        db: Session = SessionLocal()

        response = process_message(
            db=db,
            phone=phone,
            message=text
        )

        print("BOT RESPONSE:", response)

        return {"status": "received"}

    except Exception as e:

        print("ERROR:", e)

        return {"error": str(e)}