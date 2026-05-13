from sqlalchemy.orm import Session
from app.models import Service

def seed_services(db: Session):
    existing = db.query(Service).first()

    if existing:
        return

    services = [
        Service(
            name="Car Wash",
            price="₹499",
            description="Complete exterior foam wash"
        ),
        Service(
            name="Car Polish",
            price="₹1499",
            description="Machine polish with shine"
        ),
        Service(
            name="Interior Cleaning",
            price="₹999",
            description="Deep interior cleaning"
        )
    ]

    db.add_all(services)
    db.commit()
