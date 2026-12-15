from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None
    phone: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# Vehicle Schemas
class VehicleBase(BaseModel):
    license_plate: str
    vehicle_type: str
    make: Optional[str] = None
    model: Optional[str] = None
    color: Optional[str] = None


class VehicleCreate(VehicleBase):
    pass


class VehicleResponse(VehicleBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Parking Slot Schemas
class ParkingSlotBase(BaseModel):
    slot_number: str
    floor: int
    zone: str
    slot_type: str
    hourly_rate: float
    is_covered: bool = False
    is_ev_charging: bool = False


class ParkingSlotCreate(ParkingSlotBase):
    pass


class ParkingSlotResponse(ParkingSlotBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


# Reservation Schemas
class ReservationBase(BaseModel):
    vehicle_id: int
    slot_id: int
    start_time: datetime
    end_time: datetime


class ReservationCreate(ReservationBase):
    pass


class ReservationResponse(ReservationBase):
    id: int
    user_id: int
    status: str
    total_amount: float
    created_at: datetime

    class Config:
        from_attributes = True


# Token Schema
class Token(BaseModel):
    access_token: str
    token_type: str
