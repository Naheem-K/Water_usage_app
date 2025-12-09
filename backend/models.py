from sqlalchemy import Column, Integer, Float, Date,String
from .database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)

class WaterUsage(Base):
    __tablename__ = "water_usage"
    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, nullable=False)
    tap_liters = Column(Float, nullable=False)
    shower_liters = Column(Float, nullable=False)
    kitchen_liters = Column(Float, nullable=False)
    washing_machine_liters = Column(Float, nullable=False)
