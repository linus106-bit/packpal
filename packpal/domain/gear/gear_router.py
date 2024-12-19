from fastapi import APIRouter

from packpal.app.database import SessionLocal
from packpal.app.models import Gear

router = APIRouter(
    prefix="/api/gear",
)

@router.get("/list")
def gear_list():
    db = SessionLocal()
    _gear_list = db.query(Gear).order_by(Gear.create_date.desc()).all()
    db.close()
    return _gear_list