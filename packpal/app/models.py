from sqlalchemy import Column, Integer, String, Text, DateTime

from packpal.app.database import Base


class Gear(Base):
    __tablename__ = "gear"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    create_date = Column(DateTime, nullable=False)