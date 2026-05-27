from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from database import get_db
from models import PlantingRecord, FarmingActivity, Plot
from schemas import (
    RecordCreate, RecordUpdate, RecordOut,
    ActivityCreate, ActivityUpdate, ActivityOut,
)

router = APIRouter(prefix="/api", tags=["records"])


@router.get("/records", response_model=List[RecordOut])
def list_records(
    plot_id: Optional[int] = None,
    season: Optional[str] = None,
    year: Optional[int] = None,
    is_anomaly: Optional[int] = None,
    db: Session = Depends(get_db),
):
    q = db.query(PlantingRecord)
    if plot_id:
        q = q.filter(PlantingRecord.plot_id == plot_id)
    if season:
        q = q.filter(PlantingRecord.season == season)
    if year:
        q = q.filter(PlantingRecord.year == year)
    if is_anomaly is not None:
        q = q.filter(PlantingRecord.is_anomaly == is_anomaly)
    records = q.order_by(PlantingRecord.created_at.desc()).all()
    result = []
    for r in records:
        out = RecordOut.model_validate(r)
        out.plot_name = r.plot.name if r.plot else None
        result.append(out)
    return result


@router.post("/records", response_model=RecordOut)
def create_record(data: RecordCreate, db: Session = Depends(get_db)):
    plot = db.query(Plot).filter(Plot.id == data.plot_id).first()
    if not plot:
        raise HTTPException(status_code=404, detail="地块不存在")
    record = PlantingRecord(**data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    out = RecordOut.model_validate(record)
    out.plot_name = plot.name
    return out


@router.get("/records/by-season")
def records_by_season(
    year: Optional[int] = None,
    season: Optional[str] = None,
    db: Session = Depends(get_db),
):
    q = db.query(PlantingRecord)
    if year:
        q = q.filter(PlantingRecord.year == year)
    if season:
        q = q.filter(PlantingRecord.season == season)
    records = q.order_by(PlantingRecord.year.desc(), PlantingRecord.sowing_date.desc()).all()
    result = []
    for r in records:
        item = RecordOut.model_validate(r)
        item.plot_name = r.plot.name if r.plot else None
        result.append(item)
    return result


@router.get("/records/compare")
def compare_records(ids: str = Query(...), db: Session = Depends(get_db)):
    id_list = [int(x) for x in ids.split(",") if x.strip()]
    records = db.query(PlantingRecord).filter(PlantingRecord.id.in_(id_list)).all()
    result = []
    for r in records:
        item = RecordOut.model_validate(r)
        item.plot_name = r.plot.name if r.plot else None
        result.append(item)
    return result


@router.get("/records/anomalies", response_model=List[RecordOut])
def list_anomalies(db: Session = Depends(get_db)):
    records = db.query(PlantingRecord).filter(PlantingRecord.is_anomaly == 1).order_by(PlantingRecord.created_at.desc()).all()
    result = []
    for r in records:
        item = RecordOut.model_validate(r)
        item.plot_name = r.plot.name if r.plot else None
        result.append(item)
    return result


@router.get("/records/{record_id}", response_model=RecordOut)
def get_record(record_id: int, db: Session = Depends(get_db)):
    record = db.query(PlantingRecord).filter(PlantingRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    out = RecordOut.model_validate(record)
    out.plot_name = record.plot.name if record.plot else None
    return out


@router.put("/records/{record_id}", response_model=RecordOut)
def update_record(record_id: int, data: RecordUpdate, db: Session = Depends(get_db)):
    record = db.query(PlantingRecord).filter(PlantingRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(record, key, value)
    db.commit()
    db.refresh(record)
    out = RecordOut.model_validate(record)
    out.plot_name = record.plot.name if record.plot else None
    return out


@router.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    record = db.query(PlantingRecord).filter(PlantingRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    db.delete(record)
    db.commit()
    return {"message": "删除成功"}


# --- Activities (时间线活动) ---

@router.get("/records/{record_id}/activities", response_model=List[ActivityOut])
def list_activities(record_id: int, db: Session = Depends(get_db)):
    return db.query(FarmingActivity).filter(
        FarmingActivity.record_id == record_id
    ).order_by(FarmingActivity.activity_date.asc()).all()


@router.post("/records/{record_id}/activities", response_model=ActivityOut)
def create_activity(record_id: int, data: ActivityCreate, db: Session = Depends(get_db)):
    record = db.query(PlantingRecord).filter(PlantingRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    activity = FarmingActivity(record_id=record_id, **data.model_dump())
    db.add(activity)
    db.commit()
    db.refresh(activity)
    return activity


@router.put("/activities/{activity_id}", response_model=ActivityOut)
def update_activity(activity_id: int, data: ActivityUpdate, db: Session = Depends(get_db)):
    activity = db.query(FarmingActivity).filter(FarmingActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(activity, key, value)
    db.commit()
    db.refresh(activity)
    return activity


@router.delete("/activities/{activity_id}")
def delete_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.query(FarmingActivity).filter(FarmingActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="活动不存在")
    db.delete(activity)
    db.commit()
    return {"message": "删除成功"}
