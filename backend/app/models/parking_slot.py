from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum


class SlotStatus(str, enum.Enum):
    AVAILABLE = "available"
    OCCUPIED = "occupied"
    RESERVED = "reserved"
    MAINTENANCE = "maintenance"


class SlotType(str, enum.Enum):
    COMPACT = "compact"
    STANDARD = "standard"
    LARGE = "large"
    BIKE = "bike"
    DISABLED = "disabled"


class ParkingSlot(Base):
    __tablename__ = "parking_slots"

    id = Column(Integer, primary_key=True, index=True)
    slot_number = Column(String(20), unique=True, index=True, nullable=False)
    floor = Column(Integer, nullable=False)
    zone = Column(String(50), nullable=False)
    slot_type = Column(Enum(SlotType), default=SlotType.STANDARD, nullable=False)
    status = Column(Enum(SlotStatus), default=SlotStatus.AVAILABLE, nullable=False)
    hourly_rate = Column(Float, nullable=False)
    is_covered = Column(Boolean, default=False)
    is_ev_charging = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
