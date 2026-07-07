from sqlalchemy.orm import Session
from model import ParkingRequestDTO, ParkingModel
from fastapi import HTTPException, status

def get_parking_slots(db : Session):
    return db.query(ParkingModel).all()

def get_parking_slot_by_id(db : Session, parking_id : int):
    found = db.query(ParkingModel).filter(ParkingModel.id == parking_id).first()
    
    if not found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parking slot not found"
        )
        
    return found

def create_parking_slots(db : Session, slot : ParkingRequestDTO):
    try:
        new_slot = ParkingModel( 
            slot_code = slot.slot_code,
            zone_name = slot.zone_name,
            max_weight = slot.max_weight,
            is_available = slot.is_available
        )

        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return {
            "statusCode": status.HTTP_201_CREATED,
            "message": "Thêm thành công"
        }
    except Exception as e:
        raise HTTPException (
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= f"Lỗi: {str(e)}"
        )