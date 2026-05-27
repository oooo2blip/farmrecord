from datetime import datetime
from sqlalchemy import Column, Integer, Text, Float, ForeignKey, event
from sqlalchemy.orm import relationship
from database import Base


def _now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class Plot(Base):
    __tablename__ = "plots"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text, nullable=False)
    area = Column(Float)
    location = Column(Text)
    soil_type = Column(Text)
    notes = Column(Text)
    created_at = Column(Text, default=_now)
    updated_at = Column(Text, default=_now, onupdate=_now)

    records = relationship("PlantingRecord", back_populates="plot", cascade="all, delete-orphan")


class PlantingRecord(Base):
    __tablename__ = "planting_records"

    id = Column(Integer, primary_key=True, autoincrement=True)
    plot_id = Column(Integer, ForeignKey("plots.id"), nullable=False)
    batch_name = Column(Text)
    variety = Column(Text)
    sowing_date = Column(Text)
    harvest_date = Column(Text)
    season = Column(Text)
    year = Column(Integer)
    soil_condition = Column(Text)
    yield_amount = Column(Float)
    yield_per_mu = Column(Float)
    status = Column(Text, server_default="active")
    is_anomaly = Column(Integer, server_default="0")
    anomaly_desc = Column(Text)
    notes = Column(Text)
    created_at = Column(Text, default=_now)
    updated_at = Column(Text, default=_now, onupdate=_now)

    plot = relationship("Plot", back_populates="records")
    activities = relationship("FarmingActivity", back_populates="record", cascade="all, delete-orphan")
    costs = relationship("Cost", back_populates="record", cascade="all, delete-orphan")


class FarmingActivity(Base):
    __tablename__ = "farming_activities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    record_id = Column(Integer, ForeignKey("planting_records.id"), nullable=False)
    activity_type = Column(Text, nullable=False)
    activity_date = Column(Text, nullable=False)
    description = Column(Text)
    dosage = Column(Text)
    weather = Column(Text)
    notes = Column(Text)
    created_at = Column(Text, default=_now)

    record = relationship("PlantingRecord", back_populates="activities")


class Cost(Base):
    __tablename__ = "costs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    record_id = Column(Integer, ForeignKey("planting_records.id"), nullable=False)
    cost_type = Column(Text, nullable=False)
    item_name = Column(Text)
    quantity = Column(Float)
    unit = Column(Text)
    unit_price = Column(Float)
    total_price = Column(Float)
    cost_date = Column(Text)
    notes = Column(Text)
    created_at = Column(Text, default=_now)

    record = relationship("PlantingRecord", back_populates="costs")
