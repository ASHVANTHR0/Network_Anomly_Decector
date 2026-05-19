from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TrafficData(BaseModel):
    duration: float
    src_bytes: float
    dst_bytes: float
    count: int
    srv_count: int
    same_srv_rate: float
    diff_srv_rate: float

class PredictionResponse(BaseModel):
    is_anomaly: bool
    score: float
    timestamp: datetime

class AnomalyLogSchema(TrafficData):
    id: int
    timestamp: datetime
    is_anomaly: bool
    score: float

    class Config:
        from_attributes = True
