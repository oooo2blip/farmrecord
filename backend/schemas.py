from pydantic import BaseModel
from typing import Optional


class PlotCreate(BaseModel):
    name: str
    area: Optional[float] = None
    location: Optional[str] = None
    soil_type: Optional[str] = None
    notes: Optional[str] = None


class PlotUpdate(BaseModel):
    name: Optional[str] = None
    area: Optional[float] = None
    location: Optional[str] = None
    soil_type: Optional[str] = None
    notes: Optional[str] = None


class PlotOut(BaseModel):
    id: int
    name: str
    area: Optional[float] = None
    location: Optional[str] = None
    soil_type: Optional[str] = None
    notes: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

    model_config = {"from_attributes": True}


class RecordCreate(BaseModel):
    plot_id: int
    batch_name: Optional[str] = None
    variety: Optional[str] = None
    sowing_date: Optional[str] = None
    harvest_date: Optional[str] = None
    season: Optional[str] = None
    year: Optional[int] = None
    soil_condition: Optional[str] = None
    yield_amount: Optional[float] = None
    yield_per_mu: Optional[float] = None
    status: Optional[str] = "active"
    is_anomaly: Optional[int] = 0
    anomaly_desc: Optional[str] = None
    notes: Optional[str] = None


class RecordUpdate(BaseModel):
    batch_name: Optional[str] = None
    variety: Optional[str] = None
    sowing_date: Optional[str] = None
    harvest_date: Optional[str] = None
    season: Optional[str] = None
    year: Optional[int] = None
    soil_condition: Optional[str] = None
    yield_amount: Optional[float] = None
    yield_per_mu: Optional[float] = None
    status: Optional[str] = None
    is_anomaly: Optional[int] = None
    anomaly_desc: Optional[str] = None
    notes: Optional[str] = None


class RecordOut(BaseModel):
    id: int
    plot_id: int
    batch_name: Optional[str] = None
    variety: Optional[str] = None
    sowing_date: Optional[str] = None
    harvest_date: Optional[str] = None
    season: Optional[str] = None
    year: Optional[int] = None
    soil_condition: Optional[str] = None
    yield_amount: Optional[float] = None
    yield_per_mu: Optional[float] = None
    status: Optional[str] = None
    is_anomaly: Optional[int] = None
    anomaly_desc: Optional[str] = None
    notes: Optional[str] = None
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    plot_name: Optional[str] = None

    model_config = {"from_attributes": True}


class ActivityCreate(BaseModel):
    activity_type: str
    activity_date: str
    description: Optional[str] = None
    dosage: Optional[str] = None
    weather: Optional[str] = None
    notes: Optional[str] = None


class ActivityUpdate(BaseModel):
    activity_type: Optional[str] = None
    activity_date: Optional[str] = None
    description: Optional[str] = None
    dosage: Optional[str] = None
    weather: Optional[str] = None
    notes: Optional[str] = None


class ActivityOut(BaseModel):
    id: int
    record_id: int
    activity_type: str
    activity_date: str
    description: Optional[str] = None
    dosage: Optional[str] = None
    weather: Optional[str] = None
    notes: Optional[str] = None
    created_at: Optional[str] = None

    model_config = {"from_attributes": True}


class CostCreate(BaseModel):
    cost_type: str
    item_name: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    unit_price: Optional[float] = None
    total_price: Optional[float] = None
    cost_date: Optional[str] = None
    notes: Optional[str] = None


class CostUpdate(BaseModel):
    cost_type: Optional[str] = None
    item_name: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    unit_price: Optional[float] = None
    total_price: Optional[float] = None
    cost_date: Optional[str] = None
    notes: Optional[str] = None


class CostOut(BaseModel):
    id: int
    record_id: int
    cost_type: str
    item_name: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    unit_price: Optional[float] = None
    total_price: Optional[float] = None
    cost_date: Optional[str] = None
    notes: Optional[str] = None
    created_at: Optional[str] = None

    model_config = {"from_attributes": True}
