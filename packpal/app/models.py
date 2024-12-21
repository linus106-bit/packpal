from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import text
from packpal.app.database import Base


class Gear(Base):
    __tablename__ = "gear"

    id = Column(Integer, primary_key=True)
    company = Column(String,nullable=False,server_default=text("'Unknown'"))
    name = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    create_date = Column(DateTime, nullable=False)