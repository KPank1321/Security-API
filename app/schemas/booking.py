from pydantic import BaseModel

class BookingCreate(BaseModel):
    customer_name: str
    room: str

class BookingRead(BookingCreate):
    id: int

    class Config:
        from_attributes = True
