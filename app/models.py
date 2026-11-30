# SQLAlchemy модели

#    2) Создание модели:
from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    firstname = Column(String(100), nullable=False)
    lastname = Column(String(100), nullable=False)
    totalprice = Column(Integer, nullable=False)
    depositpaid = Column(Boolean, default=False)
    checkin = Column(String(10), nullable=False)  # дата как строка
    checkout = Column(String(10), nullable=False)
    additionalneeds = Column(String(200), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())