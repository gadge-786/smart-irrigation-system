from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import PumpLog, Settings

router = APIRouter(prefix="/irrigation", tags=["Irrigation"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/start")
def start_pump(db: Session = Depends(get_db)):
    log = PumpLog(status="ON")
    db.add(log)
    db.commit()
    return {"message": "Pump Started"}

@router.post("/stop")
def stop_pump(db: Session = Depends(get_db)):
    log = PumpLog(status="OFF")
    db.add(log)
    db.commit()
    return {"message": "Pump Stopped"}

@router.get("/status")
def pump_status(db: Session = Depends(get_db)):
    last = db.query(PumpLog).order_by(PumpLog.id.desc()).first()
    return {"pump_status": last.status if last else "OFF"}