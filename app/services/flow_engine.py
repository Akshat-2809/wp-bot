from sqlalchemy.orm import Session

from app.models import (
    UserState,
    Booking,
    Service
)

AVAILABLE_SLOTS = [
    "10AM",
    "11AM",
    "12PM",
    "2PM",
    "3PM"
]

def generate_services_menu(services):
    menu = "Welcome to GlossyGo 🚘\n\n"

    for service in services:
        menu += (
            f"{service.id}. "
            f"{service.name} - "
            f"{service.price}\n"
        )

    return menu

def process_message(
    db: Session,
    phone: str,
    message: str
):
    user = db.query(UserState).filter(
        UserState.phone == phone
    ).first()

    services = db.query(Service).all()

    # NEW USER
    if not user:
        user = UserState(
            phone=phone,
            state="MAIN_MENU"
        )

        db.add(user)
        db.commit()

        return {
            "reply": generate_services_menu(services)
        }

    # MAIN MENU
    elif user.state == "MAIN_MENU":
        # RESET MENU COMMANDS
        if message.lower() in ["hi", "hello", "menu"]:
            return {
                "reply": generate_services_menu(services)
            }

        # VALIDATE SERVICE NUMBER
        if not message.isdigit():
            return {
                "reply": "Please select a valid service number."
            }

        selected_service = db.query(Service).filter(
            Service.id == int(message)
        ).first()

        if not selected_service:
            return {
                "reply": "Invalid service selected."
            }

        user.selected_service_id = selected_service.id
        user.state = "ASK_SLOT"

        db.commit()

        return {
            "reply": (
                f"{selected_service.name} selected 🚘\n\n"
                f"Price: {selected_service.price}\n"
                f"{selected_service.description}\n\n"
                "Available slots:\n"
                "10AM\n"
                "11AM\n"
                "12PM\n"
                "2PM\n"
                "3PM\n\n"
                "Reply with preferred slot."
            )
        }

    # SLOT BOOKING
    elif user.state == "ASK_SLOT":
        slot = message.upper()

        if slot not in AVAILABLE_SLOTS:
            return {
                "reply": "Invalid slot selected."
            }

        existing = db.query(Booking).filter(
            Booking.slot == slot
        ).first()

        if existing:
            return {
                "reply": (
                    f"{slot} already booked.\n"
                    "Try another slot."
                )
            }

        booking = Booking(
            phone=phone,
            service_id=user.selected_service_id,
            slot=slot
        )

        db.add(booking)
        user.state = "BOOKED"
        db.commit()

        service = db.query(Service).filter(
            Service.id == user.selected_service_id
        ).first()

        return {
            "reply": (
                "✅ Booking Confirmed\n\n"
                f"Service: {service.name}\n"
                f"Slot: {slot}"
            )
        }

    # RESET AFTER BOOKING
    elif user.state == "BOOKED":
        user.state = "MAIN_MENU"
        user.selected_service_id = None

        db.commit()

        return {
            "reply": generate_services_menu(services)
        }

    return {
        "reply": "Unhandled state."
    }
