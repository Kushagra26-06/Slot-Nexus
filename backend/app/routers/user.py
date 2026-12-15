from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models import User, Vehicle, ParkingSlot, Reservation
from app.models.schemas import VehicleCreate, VehicleResponse, ParkingSlotResponse, ReservationCreate, ReservationResponse
from app.utils.auth import get_current_active_user

router = APIRouter()


# Vehicle Management
@router.post("/vehicles", response_model=VehicleResponse)
def add_vehicle(
    vehicle: VehicleCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # Check if license plate already exists
    db_vehicle = db.query(Vehicle).filter(Vehicle.license_plate == vehicle.license_plate).first()
    if db_vehicle:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vehicle with this license plate already registered"
        )
    
    db_vehicle = Vehicle(
        user_id=current_user.id,
        license_plate=vehicle.license_plate,
        vehicle_type=vehicle.vehicle_type,
        make=vehicle.make,
        model=vehicle.model,
        color=vehicle.color
    )
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    
    return db_vehicle


@router.get("/vehicles", response_model=List[VehicleResponse])
def get_vehicles(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    vehicles = db.query(Vehicle).filter(Vehicle.user_id == current_user.id).all()
    return vehicles


# Parking Slots
@router.get("/slots", response_model=List[ParkingSlotResponse])
def get_available_slots(
    db: Session = Depends(get_db)
):
    slots = db.query(ParkingSlot).filter(ParkingSlot.status == "available").all()
    return slots


@router.get("/slots/{slot_id}", response_model=ParkingSlotResponse)
def get_slot(
    slot_id: int,
    db: Session = Depends(get_db)
):
    slot = db.query(ParkingSlot).filter(ParkingSlot.id == slot_id).first()
    if not slot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Slot not found"
        )
    return slot


# Reservations
@router.post("/reservations", response_model=ReservationResponse)
def create_reservation(
    reservation: ReservationCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # Check if slot exists and is available
    slot = db.query(ParkingSlot).filter(ParkingSlot.id == reservation.slot_id).first()
    if not slot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Slot not found"
        )
    
    if slot.status != "available":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Slot is not available"
        )
    
    # Check if vehicle belongs to user
    vehicle = db.query(Vehicle).filter(
        Vehicle.id == reservation.vehicle_id,
        Vehicle.user_id == current_user.id
    ).first()
    if not vehicle:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Vehicle not found or does not belong to user"
        )
    
    # Calculate total amount
    duration_hours = (reservation.end_time - reservation.start_time).total_seconds() / 3600
    total_amount = duration_hours * slot.hourly_rate
    
    # Create reservation
    db_reservation = Reservation(
        user_id=current_user.id,
        vehicle_id=reservation.vehicle_id,
        slot_id=reservation.slot_id,
        start_time=reservation.start_time,
        end_time=reservation.end_time,
        status="confirmed",
        total_amount=total_amount
    )
    
    # Update slot status
    slot.status = "reserved"
    
    db.add(db_reservation)
    db.commit()
    db.refresh(db_reservation)
    
    return db_reservation


@router.get("/reservations", response_model=List[ReservationResponse])
def get_reservations(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    reservations = db.query(Reservation).filter(Reservation.user_id == current_user.id).all()
    return reservations


@router.delete("/reservations/{reservation_id}")
def cancel_reservation(
    reservation_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    reservation = db.query(Reservation).filter(
        Reservation.id == reservation_id,
        Reservation.user_id == current_user.id
    ).first()
    
    if not reservation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reservation not found"
        )
    
    if reservation.status == "cancelled":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Reservation already cancelled"
        )
    
    # Update reservation status
    reservation.status = "cancelled"
    
    # Update slot status back to available
    slot = db.query(ParkingSlot).filter(ParkingSlot.id == reservation.slot_id).first()
    if slot:
        slot.status = "available"
    
    db.commit()
    
    return {"message": "Reservation cancelled successfully"}
