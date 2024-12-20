from fastapi import APIRouter

from packpal.app.database import SessionLocal, get_db
from packpal.app.models import Gear
from packpal.domain.gear import gear_schema
router = APIRouter(
    prefix="/api/gear",
)

@router.get("/list", response_model=list[gear_schema.Gear])
def gear_list():
    db = SessionLocal()
    with get_db() as db:
        _gear_list = db.query(Gear).order_by(Gear.create_date.desc()).all()
    return _gear_list
