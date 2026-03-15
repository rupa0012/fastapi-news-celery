from sqlalchemy import Column, Integer,DateTime,String
from .database import Base
import datetime

class News(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500))
    description = Column(String(1000))
    url = Column(String(500))
    source = Column(String(200))
    published_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)