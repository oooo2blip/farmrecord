from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from database import get_db
from models import Cost, PlantingRecord
from schemas import CostCreate, CostUpdate, CostOut

router = APIRouter(prefix="/api", tags=["costs"])


@router.get("/records/{record_id}/costs", response_model=List[CostOut])
def list_costs(record_id: int, db: Session = Depends(get_db)):
    return db.query(Cost).filter(Cost.record_id == record_id).order_by(Cost.cost_date.desc()).all()


@router.post("/records/{record_id}/costs", response_model=CostOut)
def create_cost(record_id: int, data: CostCreate, db: Session = Depends(get_db)):
    record = db.query(PlantingRecord).filter(PlantingRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")
    cost = Cost(record_id=record_id, **data.model_dump())
    db.add(cost)
    db.commit()
    db.refresh(cost)
    return cost


@router.put("/costs/{cost_id}", response_model=CostOut)
def update_cost(cost_id: int, data: CostUpdate, db: Session = Depends(get_db)):
    cost = db.query(Cost).filter(Cost.id == cost_id).first()
    if not cost:
        raise HTTPException(status_code=404, detail="成本记录不存在")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(cost, key, value)
    db.commit()
    db.refresh(cost)
    return cost


@router.delete("/costs/{cost_id}")
def delete_cost(cost_id: int, db: Session = Depends(get_db)):
    cost = db.query(Cost).filter(Cost.id == cost_id).first()
    if not cost:
        raise HTTPException(status_code=404, detail="成本记录不存在")
    db.delete(cost)
    db.commit()
    return {"message": "删除成功"}


@router.get("/costs/summary")
def cost_summary(
    plot_id: Optional[int] = None,
    year: Optional[int] = None,
    record_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    q = db.query(Cost)
    if record_id:
        q = q.filter(Cost.record_id == record_id)
    elif plot_id or year:
        sub = db.query(PlantingRecord.id)
        if plot_id:
            sub = sub.filter(PlantingRecord.plot_id == plot_id)
        if year:
            sub = sub.filter(PlantingRecord.year == year)
        record_ids = [r[0] for r in sub.all()]
        q = q.filter(Cost.record_id.in_(record_ids))

    costs = q.all()
    summary = {"labor": 0, "material": 0, "equipment": 0, "other": 0, "total": 0}
    for c in costs:
        amount = c.total_price or 0
        if c.cost_type in summary:
            summary[c.cost_type] += amount
        else:
            summary["other"] += amount
        summary["total"] += amount
    return summary
