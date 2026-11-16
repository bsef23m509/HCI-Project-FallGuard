"""
FallGuard - Alert Service
Manages the alert state machine and incident lifecycle.

State machine:
  DETECTED → COUNTDOWN → CANCELLED (false alarm)
                        → CONFIRMED (user confirms emergency)
                        → EXPIRED   (countdown runs out) → ALERTED
  ALERTED  → ACKNOWLEDGED (caregiver responds)
           → NO_RESPONSE  (timeout, no caregiver response)
"""

import random
from datetime import datetime
from sqlalchemy.orm import Session

from backend.database.models import Incident

COUNTDOWN_SECONDS  = 30     # time the elderly user has to cancel
CAREGIVER_TIMEOUT  = 300    # 5 min before marking NO_RESPONSE (simulated)


def create_incident(db: Session,
                    window_index: int,
                    ground_truth_class: str,
                    predicted_class: str,
                    fall_probability: float,
                    confidence: float) -> Incident:
    """Create a new DETECTED incident in the database."""
    battery = random.randint(60, 100)   # simulated device battery

    incident = Incident(
        window_index=window_index,
        ground_truth_class=ground_truth_class,
        predicted_class=predicted_class,
        fall_probability=fall_probability,
        confidence=confidence,
        status="DETECTED",
        simulated_battery=battery,
    )
    db.add(incident)
    db.commit()
    db.refresh(incident)
    return incident


def cancel_incident(db: Session, incident_id: int) -> Incident:
    """Cancel a DETECTED/COUNTDOWN incident (false alarm)."""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if incident is None:
        raise ValueError(f"Incident {incident_id} not found.")
    if incident.status not in ("DETECTED", "COUNTDOWN"):
        raise ValueError(
            f"Cannot cancel incident in state '{incident.status}'."
        )
    incident.status       = "CANCELLED"
    incident.cancelled_at = datetime.utcnow()
    incident.is_false_alarm = True
    db.commit()
    db.refresh(incident)
    return incident


def confirm_incident(db: Session, incident_id: int) -> Incident:
    """Confirm emergency — transitions to ALERTED."""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if incident is None:
        raise ValueError(f"Incident {incident_id} not found.")
    if incident.status not in ("DETECTED", "COUNTDOWN"):
        raise ValueError(
            f"Cannot confirm incident in state '{incident.status}'."
        )
    incident.status       = "ALERTED"
    incident.confirmed_at = datetime.utcnow()
    incident.alert_sent_at = datetime.utcnow()
    db.commit()
    db.refresh(incident)
    return incident


def expire_countdown(db: Session, incident_id: int) -> Incident:
    """Countdown expired — auto-send alert."""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if incident is None:
        raise ValueError(f"Incident {incident_id} not found.")
    if incident.status not in ("DETECTED", "COUNTDOWN"):
        raise ValueError(
            f"Cannot expire incident in state '{incident.status}'."
        )
    incident.status        = "ALERTED"
    incident.alert_sent_at = datetime.utcnow()
    db.commit()
    db.refresh(incident)
    return incident


def acknowledge_incident(db: Session, incident_id: int,
                          caregiver_note: str = "") -> Incident:
    """Caregiver acknowledges the alert."""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if incident is None:
        raise ValueError(f"Incident {incident_id} not found.")
    if incident.status != "ALERTED":
        raise ValueError(
            f"Cannot acknowledge incident in state '{incident.status}'."
        )
    incident.status            = "ACKNOWLEDGED"
    incident.acknowledged_at   = datetime.utcnow()
    incident.caregiver_note    = caregiver_note
    db.commit()
    db.refresh(incident)
    return incident


def mark_no_response(db: Session, incident_id: int) -> Incident:
    """Mark alert as unanswered after caregiver timeout."""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if incident is None:
        raise ValueError(f"Incident {incident_id} not found.")
    if incident.status != "ALERTED":
        raise ValueError(
            f"Cannot mark NO_RESPONSE for incident in state '{incident.status}'."
        )
    incident.status = "NO_RESPONSE"
    db.commit()
    db.refresh(incident)
    return incident


def get_active_incidents(db: Session) -> list:
    """Return incidents that need attention (DETECTED, COUNTDOWN, ALERTED)."""
    return (
        db.query(Incident)
        .filter(Incident.status.in_(["DETECTED", "COUNTDOWN", "ALERTED"]))
        .order_by(Incident.created_at.desc())
        .all()
    )


def get_all_incidents(db: Session, limit: int = 50) -> list:
    return (
        db.query(Incident)
        .order_by(Incident.created_at.desc())
        .limit(limit)
        .all()
    )
