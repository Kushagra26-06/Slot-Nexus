from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import Optional
from pydantic import BaseModel

from app.core.database import get_db
from app.models import User, Vehicle, ParkingSlot, Reservation, SlotStatus, ReservationStatus
from app.utils.auth import get_current_admin_user

router = APIRouter()


class SlotCreate(BaseModel):
    slot_number: str
    floor: int = 1
    zone: str = "A"
    slot_type: str = "standard"
    hourly_rate: float = 5.0
    is_covered: bool = False
    is_ev_charging: bool = False


class SlotUpdate(BaseModel):
    hourly_rate: Optional[float] = None
    status: Optional[str] = None
    slot_type: Optional[str] = None
    is_covered: Optional[bool] = None
    is_ev_charging: Optional[bool] = None


class BookingStatusUpdate(BaseModel):
    status: str


@router.get("/overview")
def get_admin_overview(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    slots = db.query(ParkingSlot).all()
    total_slots = len(slots)
    available_slots = sum(1 for s in slots if getattr(s.status, "value", s.status) == "available")
    occupied_slots = sum(1 for s in slots if getattr(s.status, "value", s.status) == "occupied")
    reserved_slots = sum(1 for s in slots if getattr(s.status, "value", s.status) == "reserved")
    maintenance_slots = sum(1 for s in slots if getattr(s.status, "value", s.status) == "maintenance")
    allocated_slots = occupied_slots + reserved_slots

    total_users = db.query(User).filter(User.role != "admin").count()
    reservations = db.query(Reservation).order_by(Reservation.created_at.desc()).all()

    active_sessions = sum(
        1 for r in reservations
        if getattr(r.status, "value", r.status) in ("active", "confirmed", "pending")
    )
    today = datetime.utcnow().date()
    bookings_today = sum(
        1 for r in reservations
        if r.created_at and r.created_at.date() == today
    )
    total_revenue = sum(
        float(r.total_amount or 0) for r in reservations
        if getattr(r.status, "value", r.status) != "cancelled"
    )

    occupancy_pct = round((allocated_slots / total_slots) * 100, 1) if total_slots > 0 else 0.0

    # Latest active/recent booking for the featured card
    featured_booking = None
    for r in reservations:
        if getattr(r.status, "value", r.status) in ("active", "confirmed", "pending"):
            user = db.query(User).filter(User.id == r.user_id).first()
            slot = db.query(ParkingSlot).filter(ParkingSlot.id == r.slot_id).first()
            vehicle = db.query(Vehicle).filter(Vehicle.id == r.vehicle_id).first() if r.vehicle_id else None
            featured_booking = {
                "reservation_id": r.id,
                "area_name": f"Floor {slot.floor} · Zone {slot.zone}" if slot else "Main Lot",
                "customer_name": user.full_name or user.username if user else "Guest",
                "slot_number": slot.slot_number if slot else f"#{r.slot_id}",
                "vehicle_type": getattr(vehicle.vehicle_type, "value", vehicle.vehicle_type) if vehicle else "Standard",
                "license_plate": vehicle.license_plate if vehicle else "N/A",
                "status": getattr(r.status, "value", r.status),
                "total_amount": float(r.total_amount or 0),
            }
            break

    # Zone breakdown
    zones = {}
    for s in slots:
        z_key = f"Floor {s.floor} - Zone {s.zone}"
        if z_key not in zones:
            zones[z_key] = {"zone": z_key, "total": 0, "vacant": 0, "allocated": 0, "maintenance": 0}
        zones[z_key]["total"] += 1
        st = getattr(s.status, "value", s.status)
        if st == "available":
            zones[z_key]["vacant"] += 1
        elif st in ("occupied", "reserved"):
            zones[z_key]["allocated"] += 1
        else:
            zones[z_key]["maintenance"] += 1

    return {
        "stats": {
            "total_slots": total_slots,
            "available_slots": available_slots,
            "allocated_slots": allocated_slots,
            "occupied_slots": occupied_slots,
            "reserved_slots": reserved_slots,
            "maintenance_slots": maintenance_slots,
            "total_users": total_users,
            "active_sessions": active_sessions,
            "bookings_today": bookings_today,
            "total_revenue": round(total_revenue, 2),
            "occupancy_pct": occupancy_pct,
        },
        "featured_booking": featured_booking,
        "zones": list(zones.values()),
    }


@router.get("/slots")
def get_all_slots(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    slots = db.query(ParkingSlot).order_by(ParkingSlot.floor, ParkingSlot.zone, ParkingSlot.slot_number).all()
    result = []
    for s in slots:
        st = getattr(s.status, "value", s.status)
        # Find active reservation for this slot if any
        active_res = (
            db.query(Reservation)
            .filter(
                Reservation.slot_id == s.id,
                Reservation.status.in_(["active", "confirmed", "pending"])
            )
            .order_by(Reservation.created_at.desc())
            .first()
        )
        occupant = None
        if active_res:
            user = db.query(User).filter(User.id == active_res.user_id).first()
            vehicle = db.query(Vehicle).filter(Vehicle.id == active_res.vehicle_id).first() if active_res.vehicle_id else None
            occupant = {
                "reservation_id": active_res.id,
                "customer_name": (user.full_name or user.username) if user else "User",
                "license_plate": vehicle.license_plate if vehicle else "N/A",
                "start_time": active_res.start_time.isoformat() if active_res.start_time else None,
                "end_time": active_res.end_time.isoformat() if active_res.end_time else None,
            }

        result.append({
            "id": s.id,
            "slot_number": s.slot_number,
            "floor": s.floor,
            "zone": s.zone,
            "slot_type": getattr(s.slot_type, "value", s.slot_type),
            "status": st,
            "is_allocated": st in ("occupied", "reserved"),
            "hourly_rate": float(s.hourly_rate),
            "is_covered": s.is_covered,
            "is_ev_charging": s.is_ev_charging,
            "occupant": occupant,
        })
    return result


@router.post("/slots", status_code=status.HTTP_201_CREATED)
def create_slot(
    payload: SlotCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    existing = db.query(ParkingSlot).filter(ParkingSlot.slot_number == payload.slot_number).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Slot {payload.slot_number} already exists")

    slot = ParkingSlot(
        slot_number=payload.slot_number.upper(),
        floor=payload.floor,
        zone=payload.zone.upper(),
        slot_type=payload.slot_type,
        hourly_rate=payload.hourly_rate,
        is_covered=payload.is_covered,
        is_ev_charging=payload.is_ev_charging,
        status="available",
    )
    db.add(slot)
    db.commit()
    db.refresh(slot)
    return {"message": f"Slot {slot.slot_number} created", "id": slot.id}


@router.patch("/slots/{slot_id}")
def update_slot(
    slot_id: int,
    payload: SlotUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    slot = db.query(ParkingSlot).filter(ParkingSlot.id == slot_id).first()
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")

    if payload.hourly_rate is not None:
        slot.hourly_rate = payload.hourly_rate
    if payload.status is not None:
        slot.status = payload.status
    if payload.slot_type is not None:
        slot.slot_type = payload.slot_type
    if payload.is_covered is not None:
        slot.is_covered = payload.is_covered
    if payload.is_ev_charging is not None:
        slot.is_ev_charging = payload.is_ev_charging

    db.commit()
    db.refresh(slot)
    return {"message": f"Slot {slot.slot_number} updated"}


@router.get("/bookings")
def get_all_bookings(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    reservations = db.query(Reservation).order_by(Reservation.created_at.desc()).all()
    result = []
    for r in reservations:
        user = db.query(User).filter(User.id == r.user_id).first()
        slot = db.query(ParkingSlot).filter(ParkingSlot.id == r.slot_id).first()
        vehicle = db.query(Vehicle).filter(Vehicle.id == r.vehicle_id).first() if r.vehicle_id else None
        result.append({
            "id": r.id,
            "customer_name": (user.full_name or user.username) if user else "Unknown",
            "customer_email": user.email if user else "",
            "slot_number": slot.slot_number if slot else f"#{r.slot_id}",
            "floor": slot.floor if slot else 1,
            "zone": slot.zone if slot else "A",
            "license_plate": vehicle.license_plate if vehicle else "N/A",
            "vehicle_type": getattr(vehicle.vehicle_type, "value", vehicle.vehicle_type) if vehicle else "Standard",
            "start_time": r.start_time.isoformat() if r.start_time else None,
            "end_time": r.end_time.isoformat() if r.end_time else None,
            "status": getattr(r.status, "value", r.status),
            "total_amount": float(r.total_amount or 0),
            "created_at": r.created_at.isoformat() if r.created_at else None,
        })
    return result


@router.patch("/bookings/{reservation_id}/status")
def update_booking_status(
    reservation_id: int,
    payload: BookingStatusUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin_user)
):
    res = db.query(Reservation).filter(Reservation.id == reservation_id).first()
    if not res:
        raise HTTPException(status_code=404, detail="Reservation not found")

    res.status = payload.status
    slot = db.query(ParkingSlot).filter(ParkingSlot.id == res.slot_id).first()
    if slot:
        if payload.status in ("completed", "cancelled"):
            slot.status = "available"
        elif payload.status == "active":
            slot.status = "occupied"
        elif payload.status in ("confirmed", "pending"):
            slot.status = "reserved"

    db.commit()
    return {"message": f"Booking #{reservation_id} marked as {payload.status}"}
