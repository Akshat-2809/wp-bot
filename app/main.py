from fastapi import FastAPI

from app.database import engine, Base, SessionLocal
from app.routes.webhook import router
from app.services.seed_data import seed_services

Base.metadata.create_all(bind=engine)

db = SessionLocal()
seed_services(db)

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "WhatsApp Booking Bot Running"}
