""" ORM-модели для локальной БД (синхронизация с restful-booker) """


from sqlalchemy import Column, Integer, String, Boolean, DateTime, func

from db.database import Base


class BookingCache(Base):
    """
        Локальный кэш бронирований.
        Синхронизируется с публичным API restful-booker.
    """
    __tablename__ = "bookings_cache"

    id = Column(Integer, primary_key=True, autoincrement=True)  # bookingid из API
    firstname = Column(String(100), nullable=False)
    lastname = Column(String(100), nullable=False)
    totalprice = Column(Integer, nullable=False)
    depositpaid = Column(Boolean, default=False)
    checkin = Column(String(10), nullable=False)
    checkout = Column(String(10), nullable=False)
    additionalneeds = Column(String(200), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<BookingCache(id={self.id}, firstname='{self.firstname}')>"
