from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ...database.database import get_db
from ...models.anomaly_log import AnomalyLog
from ...schemas.prediction_schema import TrafficData, PredictionResponse, AnomalyLogSchema
from ...services.anomaly_service import AnomalyService
from ...services.alert_service import AlertService
import datetime

router = APIRouter()
anomaly_service = AnomalyService()
alert_service = AlertService()

@router.post("/predict", response_model=PredictionResponse)
def predict_traffic(data: TrafficData, db: Session = Depends(get_db)):
    is_anomaly, score = anomaly_service.predict(data)
    
    # Save to database
    log = AnomalyLog(
        **data.model_dump(),
        is_anomaly=is_anomaly,
        score=score,
        timestamp=datetime.datetime.utcnow()
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    
    # Trigger alert if anomaly
    if is_anomaly:
        alert_service.trigger_alert(data, score)
    
    return {
        "is_anomaly": is_anomaly,
        "score": score,
        "timestamp": log.timestamp
    }

@router.get("/logs", response_model=List[AnomalyLogSchema])
def get_logs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logs = db.query(AnomalyLog).order_by(AnomalyLog.timestamp.desc()).offset(skip).limit(limit).all()
    return logs

@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    total = db.query(AnomalyLog).count()
    anomalies = db.query(AnomalyLog).filter(AnomalyLog.is_anomaly == True).count()
    return {
        "total_requests": total,
        "total_anomalies": anomalies,
        "anomaly_rate": (anomalies / total) if total > 0 else 0
    }
