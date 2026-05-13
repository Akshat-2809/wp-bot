from sqlalchemy import Column, Integer, String
from app.database import Base

class UserState(Base):
    __tablename__ = "user_states"

    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String, unique=True)
    state = Column(String)
    selected_service_id = Column(Integer, nullable=True)


class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    price = Column(String)
    description = Column(String)


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    phone = Column(String)
    service_id = Column(Integer)
    slot = Column(String)
