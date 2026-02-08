from sqlalchemy import Column, Integer, String, Float, DateTime
import datetime
from .database import Base

class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True)
    scan_type = Column(String, index=True) # 'url' or 'text'
    content = Column(String) # The URL or Text snippet
    result = Column(String) # 'safe', 'phishing'
    score = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
