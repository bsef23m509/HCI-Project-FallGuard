"""
FallGuard - FastAPI Routes
"""

import random
from datetime import datetime, timedelta
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, field_validator
from typing import Optional

from backend.database.db import get_db
from backend.database.models import Incident
from backend.services import inference_service, alert_service, data_service

router = APIRouter()

WINDOW_SIZE   = 512
COUNTDOWN_SEC = 10     # seconds before auto-escalation (10 s for demo)


# ------------------------------------------------------------------ #
# Pydantic schemas                                                     #
# ------------------------------------------------------------------ #

class PredictRequest(BaseModel):
    sensor_window: list[float] = Field(..., description=f"Exactly {WINDOW_SIZE} float sensor values.")

    @field_validator("sensor_window")
    @classmethod
    def validate_length(cls, v):
        if len(v) != WINDOW_SIZE:
            raise ValueError(f"sensor_window must have exactly {WINDOW_SIZE} values.")
        return v


class SimulateRequest(BaseModel):
    window_index: int = Field(..., ge=0, description="Index into the test set.")


class AcknowledgeRequest(BaseModel):
    caregiver_note: str = Field("", max_length=500)


# ------------------------------------------------------------------ #
# Health / info                                                        #
# ------------------------------------------------------------------ #

@router.get("/health")
def health():
    return {"status": "ok", "service": "FallGuard API"}


@router.get("/model/info")
def model_info():
    try:
        raw = inference_service.get_model_info()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))

    # Normalise metrics for the frontend (About page + Simulator)
    tm = raw.get("test_metrics", {})
    pc = tm.get("per_class", {})
    fall_pc = pc.get("fall", {})

    # Model file size
    from pathlib import Path
    model_path = Path(__file__).parents[2] / "fall_detection" / "models" / "fall_detection_pipeline.joblib"
    size_bytes = model_path.stat().st_size if model_path.exists() else None

    # Test-set window count from cached data (loads x/y_test_3 on first call)
    try:
        test_data = data_service.get_test_data()
        n_test_windows = test_data["n_windows"]
    except Exception:
        n_test_windows = None

    return {
        **raw,
        "metrics": {
            "accuracy":       tm.get("accuracy", 0),
            "roc_auc":        tm.get("roc_auc", 0),
            "fall_recall":    fall_pc.get("recall", 0),
            "fall_precision": fall_pc.get("precision", 0),
            "macro_f1":       tm.get("macro_f1", 0),
        },
        "model_size_bytes": size_bytes,
        "n_test_windows":   n_test_windows,
    }


# ------------------------------------------------------------------ #
# Monitoring status (server-computed from incident state)             #
# ------------------------------------------------------------------ #

def _compute_status(db: Session) -> dict:
    """
    Compute current monitoring status from the most recent unresolved incident.
    Auto-escalates a DETECTED incident if the countdown has expired.
    """
    active = (
        db.query(Incident)
        .filter(Incident.status.in_(["DETECTED", "ALERTED"]))
        .order_by(Incident.created_at.desc())
        .first()
    )

    # Simulated battery from latest incident (or fallback)
    battery = active.simulated_battery if active else 85

    if active is None:
        return {
            "monitoring_status": "NORMAL",
            "active_incident": None,
            "countdown_seconds_remaining": None,
            "battery": battery,
            "last_window_index": None,
            "last_predicted_class": None,
            "last_fall_probability": None,
        }

    if active.status == "DETECTED":
        age = (datetime.utcnow() - active.created_at).total_seconds()
        remaining = max(0.0, COUNTDOWN_SEC - age)

        if remaining == 0:
            # Auto-escalate: countdown expired with no user action
            active.status = "ALERTED"
            active.alert_sent_at = datetime.utcnow()
            db.commit()
            return {
                "monitoring_status": "ALERTED",
                "active_incident": active.to_dict(),
                "countdown_seconds_remaining": 0,
                "battery": battery,
                "last_window_index": active.window_index,
                "last_predicted_class": active.predicted_class,
                "last_fall_probability": active.fall_probability,
            }

        return {
            "monitoring_status": "COUNTDOWN",
            "active_incident": active.to_dict(),
            "countdown_seconds_remaining": int(remaining),
            "battery": battery,
            "last_window_index": active.window_index,
            "last_predicted_class": active.predicted_class,
            "last_fall_probability": active.fall_probability,
        }

    # ALERTED
    return {
        "monitoring_status": "ALERTED",
        "active_incident": active.to_dict(),
        "countdown_seconds_remaining": None,
        "battery": battery,
        "last_window_index": active.window_index,
        "last_predicted_class": active.predicted_class,
        "last_fall_probability": active.fall_probability,
    }


@router.get("/status")
def get_status(db: Session = Depends(get_db)):
    """Return the current monitoring state derived from the latest unresolved incident."""
    return _compute_status(db)


@router.get("/device")
def get_device(db: Session = Depends(get_db)):
    """Return simulated device information."""
    latest = (
        db.query(Incident)
        .order_by(Incident.created_at.desc())
        .first()
    )
    battery = latest.simulated_battery if latest else 85
    last_update = latest.created_at.isoformat() if latest else None

    return {
        "device_id": "WristGuard-SIM-001",
        "device_name": "WristGuard Simulator",
        "connection_status": "CONNECTED",
        "simulated_battery": battery,
        "last_update": last_update,
        "monitoring_active": True,
        "note": "All hardware values are simulated for demonstration purposes.",
    }


# ------------------------------------------------------------------ #
# Demo window sequence                                                 #
# ------------------------------------------------------------------ #

@router.get("/simulate/demo-windows")
def demo_windows():
    """Return a curated 30-window demo sequence (interleaved non-fall / fall)."""
    try:
        indices = data_service.get_demo_window_indices(n_non_fall=12, n_fall=18)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))

    data = data_service.get_test_data()
    items = []
    for step, idx in enumerate(indices):
        gt_label = int(data["y_test"][idx])
        items.append({
            "step":         step,
            "window_index": int(idx),
            "ground_truth": data["class_map"].get(gt_label, str(gt_label)),
        })
    return {"total": len(items), "windows": items}


# ------------------------------------------------------------------ #
# Prediction                                                           #
# ------------------------------------------------------------------ #

@router.post("/predict")
def predict(req: PredictRequest):
    try:
        result = inference_service.run_prediction(req.sensor_window)
        return result
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))


# ------------------------------------------------------------------ #
# Simulate — load a test-set window and run inference                  #
# ------------------------------------------------------------------ #

@router.post("/simulate")
def simulate(req: SimulateRequest, db: Session = Depends(get_db)):
    """
    Load a test-set window by index, run inference, and create an incident if
    a fall is predicted. The test dataset is cached after the first request.
    """
    # Reject if another DETECTED incident is still in countdown
    existing = (
        db.query(Incident)
        .filter(Incident.status == "DETECTED")
        .first()
    )
    if existing:
        age = (datetime.utcnow() - existing.created_at).total_seconds()
        if age < COUNTDOWN_SEC:
            raise HTTPException(
                status_code=409,
                detail=f"An active countdown is still running (incident #{existing.id}). "
                       "Cancel or wait for it to expire before simulating again.",
            )

    try:
        data = data_service.get_test_data()
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc))

    n_test = data["n_windows"]
    if req.window_index >= n_test:
        raise HTTPException(
            status_code=422,
            detail=f"window_index {req.window_index} is out of range (max {n_test - 1}).",
        )

    window    = data["X_test"][req.window_index].tolist()
    gt_label  = int(data["y_test"][req.window_index])
    gt_class  = data["class_map"].get(gt_label, str(gt_label))

    try:
        pred = inference_service.run_prediction(window)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    incident = None
    if pred["above_threshold"]:
        incident = alert_service.create_incident(
            db=db,
            window_index=req.window_index,
            ground_truth_class=gt_class,
            predicted_class=pred["predicted_class"],
            fall_probability=pred["class_probabilities"].get("fall", pred["confidence"]),
            confidence=pred["confidence"],
        )

    return {
        "window_index":     req.window_index,
        "ground_truth":     gt_class,
        "prediction":       pred,
        "incident_created": incident.to_dict() if incident else None,
    }


# ------------------------------------------------------------------ #
# Incidents CRUD                                                       #
# ------------------------------------------------------------------ #

@router.get("/incidents")
def list_incidents(limit: int = 50, db: Session = Depends(get_db)):
    incidents = alert_service.get_all_incidents(db, limit=limit)
    return [i.to_dict() for i in incidents]


@router.get("/incidents/active")
def active_incidents(db: Session = Depends(get_db)):
    incidents = alert_service.get_active_incidents(db)
    return [i.to_dict() for i in incidents]


@router.get("/incidents/{incident_id}")
def get_incident(incident_id: int, db: Session = Depends(get_db)):
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found.")
    return incident.to_dict()


@router.post("/incidents/{incident_id}/acknowledge")
def acknowledge(
    incident_id: int,
    req: AcknowledgeRequest = Body(default=AcknowledgeRequest()),
    db: Session = Depends(get_db),
):
    try:
        incident = alert_service.acknowledge_incident(db, incident_id, req.caregiver_note)
        return incident.to_dict()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.post("/incidents/{incident_id}/cancel")
def cancel(incident_id: int, db: Session = Depends(get_db)):
    try:
        incident = alert_service.cancel_incident(db, incident_id)
        return incident.to_dict()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))


@router.post("/incidents/{incident_id}/confirm")
def confirm(incident_id: int, db: Session = Depends(get_db)):
    try:
        incident = alert_service.confirm_incident(db, incident_id)
        return incident.to_dict()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
