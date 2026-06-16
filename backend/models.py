from pydantic import BaseModel
from typing import Optional

class DormitoryCreate(BaseModel):
    name: str
    region: str
    price: int
    room_type: str
    amenities: Optional[str] = None
    phone: str
    address: Optional[str] = None

class DormitoryResponse(BaseModel):
    id: int
    name: str
    region: str
    price: int
    room_type: str
    amenities: Optional[str] = None
    photo_id: Optional[str] = None
    phone: str
    address: Optional[str] = None
    rating: float

class ReviewCreate(BaseModel):
    user_id: int
    dormitory_id: int
    rating: int
    comment: Optional[str] = None