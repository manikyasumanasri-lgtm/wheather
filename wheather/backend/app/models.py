from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password_hash = Column(String)

class InsightRecord(Base):
    __tablename__ = "insight_records"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True) # Optional link to user
    location_name = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    temperature_trend = Column(String)
    precipitation_trend = Column(String)
    risk_level = Column(String)
    narrative = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
