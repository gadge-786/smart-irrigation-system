from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import SensorData
from utils.simulator import generate_sensor_data

router = APIRouter(prefix="/sensor-data", tags=["Sensor Data"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/latest")
def latest_sensor(db: Session = Depends(get_db)):
    data = generate_sensor_data()
    new_entry = SensorData(**data)
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return new_entry

@router.get("/history")
def history(db: Session = Depends(get_db)):
    return db.query(SensorData).all()