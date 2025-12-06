from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime
from database import Base

class SensorData(Base):
    __tablename__ = "sensor_data"
    id = Column(Integer, primary_key=True, index=True)
    moisture = Column(Float)
    temperature = Column(Float)
    humidity = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

class PumpLog(Base):
    __tablename__ = "pump_log"
    id = Column(Integer, primary_key=True, index=True)
    status = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Settings(Base):
    __tablename__ = "settings"
    id = Column(Integer, primary_key=True, index=True)
    moisture_threshold = Column(Float, default=30.0)