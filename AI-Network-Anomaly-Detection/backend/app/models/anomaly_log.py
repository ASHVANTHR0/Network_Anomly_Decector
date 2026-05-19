from sqlalchemy import Column, Integer, Float, String, DateTime, Boolean
from ..database.database import Base
import datetime

class AnomalyLog(Base):
    __tablename__ = "anomaly_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    duration = Column(Float)
    src_bytes = Column(Float)
    dst_bytes = Column(Float)
    count = Column(Integer)
    srv_count = Column(Integer)
    same_srv_rate = Column(Float)
    diff_srv_rate = Column(Float)
    is_anomaly = Column(Boolean)
    score = Column(Float)
