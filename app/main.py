# FastAPI приложение


#    3) Создание FastAPI приложения:
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db, engine, Base
from app.models import Booking
from pydantic import BaseModel

# Создаём таблицы при запуске
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bereg Booking API")


# Pydantic схемы
class BookingCreate(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool = False
    checkin: str
    checkout: str
    additionalneeds: str = None


class BookingResponse(BookingCreate):
    id: int

    class Config:
        from_attributes = True


# Эндпоинты
@app.post("/bookings/", response_model=BookingResponse)
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    db_booking = Booking(**booking.dict())
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking


@app.get("/bookings/{booking_id}", response_model=BookingResponse)
def get_booking(booking_id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking


@app.get("/bookings/", response_model=list[BookingResponse])
def get_bookings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(Booking).offset(skip).limit(limit).all()


@app.put("/bookings/{booking_id}", response_model=BookingResponse)
def update_booking(booking_id: int, booking: BookingCreate, db: Session = Depends(get_db)):
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not db_booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    for key, value in booking.dict().items():
        setattr(db_booking, key, value)

    db.commit()
    db.refresh(db_booking)
    return db_booking


@app.delete("/bookings/{booking_id}")
def delete_booking(booking_id: int, db: Session = Depends(get_db)):
    db_booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not db_booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    db.delete(db_booking)
    db.commit()
    return {"message": "Booking deleted"}