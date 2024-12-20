import datetime

from pydantic import BaseModel

class Gear(BaseModel):
    id: int
    name: str
    content: str
    create_date: datetime.datetime
    class Config:
        orm_mode = True