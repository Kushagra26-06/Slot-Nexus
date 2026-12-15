from app.core.database import SessionLocal
from app.models import User, Vehicle, ParkingSlot, Reservation

db = SessionLocal()

print("=" * 60)
print("USERS TABLE")
print("=" * 60)
users = db.query(User).all()
for user in users:
    print(f"ID: {user.id}")
    print(f"Email: {user.email}")
    print(f"Username: {user.username}")
    print(f"Full Name: {user.full_name}")
    print(f"Phone: {user.phone}")
    print(f"Role: {user.role}")
    print(f"Active: {user.is_active}")
    print(f"Created: {user.created_at}")
    print("-" * 40)

print("\n" + "=" * 60)
print("VEHICLES TABLE")
print("=" * 60)
vehicles = db.query(Vehicle).all()
for vehicle in vehicles:
    print(f"ID: {vehicle.id}")
    print(f"User ID: {vehicle.user_id}")
    print(f"License Plate: {vehicle.license_plate}")
    print(f"Type: {vehicle.vehicle_type}")
    print(f"Make: {vehicle.make}")
    print(f"Model: {vehicle.model}")
    print(f"Color: {vehicle.color}")
    print("-" * 40)

print("\n" + "=" * 60)
print("PARKING SLOTS TABLE")
print("=" * 60)
slots = db.query(ParkingSlot).all()
print(f"Total slots: {len(slots)}")
for slot in slots:
    print(f"{slot.slot_number} - Floor {slot.floor}, Zone {slot.zone} - Status: {slot.status}")

print("\n" + "=" * 60)
print("RESERVATIONS TABLE")
print("=" * 60)
reservations = db.query(Reservation).all()
print(f"Total reservations: {len(reservations)}")
for res in reservations:
    print(f"ID: {res.id} - User ID: {res.user_id} - Status: {res.status} - Amount: ${res.total_amount}")

db.close()
