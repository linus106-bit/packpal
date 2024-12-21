from packpal.app.database import SessionLocal
from packpal.app.models import Gear
from datetime import datetime
q = Gear(name='LV-034TK', company='SnowPeak', content='마이 테이블', create_date=datetime.now())
db = SessionLocal()
db.add(q)
db.commit()