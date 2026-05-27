from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import Optional
import io

from database import get_db
from models import PlantingRecord, FarmingActivity, Cost, Plot
from services.export_service import generate_xlsx, generate_csv

router = APIRouter(prefix="/api/export", tags=["export"])


@router.get("/summary")
def export_summary(
    plot_id: Optional[int] = None,
    year: Optional[int] = None,
    format: str = Query(default="xlsx"),
    db: Session = Depends(get_db),
):
    q = db.query(PlantingRecord)
    if plot_id:
        q = q.filter(PlantingRecord.plot_id == plot_id)
    if year:
        q = q.filter(PlantingRecord.year == year)
    records = q.order_by(PlantingRecord.year.desc(), PlantingRecord.sowing_date.desc()).all()

    data_rows = []
    for r in records:
        costs = db.query(Cost).filter(Cost.record_id == r.id).all()
        total_cost = sum(c.total_price or 0 for c in costs)
        activities = db.query(FarmingActivity).filter(FarmingActivity.record_id == r.id).all()
        data_rows.append({
            "地块": r.plot.name if r.plot else "",
            "批次": r.batch_name or "",
            "品种": r.variety or "",
            "播种日期": r.sowing_date or "",
            "收获日期": r.harvest_date or "",
            "季节": r.season or "",
            "年份": r.year or "",
            "产量(kg)": r.yield_amount or 0,
            "亩产(kg/亩)": r.yield_per_mu or 0,
            "总成本(元)": total_cost,
            "农事活动次数": len(activities),
            "是否异常": "是" if r.is_anomaly else "否",
            "异常描述": r.anomaly_desc or "",
            "备注": r.notes or "",
        })

    if format == "csv":
        output = generate_csv(data_rows)
        return StreamingResponse(
            io.BytesIO(output.encode("utf-8-sig")),
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=planting_summary.csv"},
        )
    else:
        output = generate_xlsx(data_rows)
        return StreamingResponse(
            output,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": "attachment; filename=planting_summary.xlsx"},
        )
