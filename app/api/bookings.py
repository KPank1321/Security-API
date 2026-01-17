from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.booking import BookingCreate, BookingRead
from app.services.booking_service import create_booking, get_bookings
from app.db.session import get_db
from app.core.security import verify_api_key

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"],
    dependencies=[Depends(verify_api_key)],
)

@router.post("/", response_model=BookingRead)
def create(
    booking: BookingCreate,
    db: Session = Depends(get_db),
):
    return create_booking(db, booking)

@router.get("/", response_model=list[BookingRead])
def read_all(db: Session = Depends(get_db)):
    return get_bookings(db)
