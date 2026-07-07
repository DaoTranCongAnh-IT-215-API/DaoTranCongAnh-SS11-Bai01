from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, get_db, engine
from model import ParkingRequestDTO
from parking_service import create_parking_slots, get_parking_slots, get_parking_slot_by_id

app = FastAPI(docs_url= "/")

Base.metadata.create_all(bind = engine)

@app.get("/parking-slots", tags=["Parking slots"])
def get_all_parking_slot(db : Session = Depends(get_db)):
    result = get_parking_slots(db)
    return result

@app.get("/parking-slots/{slot_id}")
def get_slot_by_id(slot_id : int, db : Session = Depends(get_db) ):
    result = get_parking_slot_by_id(db, slot_id)
    return result

@app.post("/parking-slots", tags=["Parking slots"])
def create_parking_slot(slot: ParkingRequestDTO, db: Session = Depends(get_db)):
    result = create_parking_slots(db, slot)
    return result