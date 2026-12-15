from app.core.database import SessionLocal, engine, Base
from app.models import ParkingSlot, SlotStatus, SlotType

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Check if slots already exist
existing_slots = db.query(ParkingSlot).count()
if existing_slots > 0:
    print(f"Database already has {existing_slots} slots. Skipping seed.")
    db.close()
    exit()

# Seed parking slots
slots_data = [
    # Floor 1 - Zone A
    {"slot_number": "A1", "floor": 1, "zone": "A", "slot_type": "standard", "hourly_rate": 5.0},
    {"slot_number": "A2", "floor": 1, "zone": "A", "slot_type": "standard", "hourly_rate": 5.0},
    {"slot_number": "A3", "floor": 1, "zone": "A", "slot_type": "compact", "hourly_rate": 4.0},
    {"slot_number": "A4", "floor": 1, "zone": "A", "slot_type": "compact", "hourly_rate": 4.0},
    {"slot_number": "A5", "floor": 1, "zone": "A", "slot_type": "large", "hourly_rate": 7.0},
    
    # Floor 1 - Zone B
    {"slot_number": "B1", "floor": 1, "zone": "B", "slot_type": "standard", "hourly_rate": 5.0},
    {"slot_number": "B2", "floor": 1, "zone": "B", "slot_type": "standard", "hourly_rate": 5.0},
    {"slot_number": "B3", "floor": 1, "zone": "B", "slot_type": "bike", "hourly_rate": 2.0},
    {"slot_number": "B4", "floor": 1, "zone": "B", "slot_type": "bike", "hourly_rate": 2.0},
    {"slot_number": "B5", "floor": 1, "zone": "B", "slot_type": "disabled", "hourly_rate": 5.0},
    
    # Floor 2 - Zone A
    {"slot_number": "C1", "floor": 2, "zone": "A", "slot_type": "standard", "hourly_rate": 5.0, "is_covered": True},
    {"slot_number": "C2", "floor": 2, "zone": "A", "slot_type": "standard", "hourly_rate": 5.0, "is_covered": True},
    {"slot_number": "C3", "floor": 2, "zone": "A", "slot_type": "compact", "hourly_rate": 4.0, "is_covered": True},
    {"slot_number": "C4", "floor": 2, "zone": "A", "slot_type": "large", "hourly_rate": 7.0, "is_covered": True, "is_ev_charging": True},
    {"slot_number": "C5", "floor": 2, "zone": "A", "slot_type": "standard", "hourly_rate": 5.0, "is_covered": True, "is_ev_charging": True},
    
    # Floor 2 - Zone B
    {"slot_number": "D1", "floor": 2, "zone": "B", "slot_type": "standard", "hourly_rate": 5.0, "is_covered": True},
    {"slot_number": "D2", "floor": 2, "zone": "B", "slot_type": "compact", "hourly_rate": 4.0, "is_covered": True},
    {"slot_number": "D3", "floor": 2, "zone": "B", "slot_type": "bike", "hourly_rate": 2.0, "is_covered": True},
    {"slot_number": "D4", "floor": 2, "zone": "B", "slot_type": "disabled", "hourly_rate": 5.0, "is_covered": True},
    {"slot_number": "D5", "floor": 2, "zone": "B", "slot_type": "standard", "hourly_rate": 5.0, "is_covered": True},
]

for slot_data in slots_data:
    slot = ParkingSlot(**slot_data)
    db.add(slot)

db.commit()
print(f"Successfully seeded {len(slots_data)} parking slots")
db.close()
