"""
FallGuard - SQLAlchemy ORM Models
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from backend.database.db import Base


class Incident(Base):
    __tablename__ = "incidents"

    id                  = Column(Integer, primary_key=True, index=True)
    created_at          = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at          = Column(DateTime, default=datetime.utcnow,
                                 onupdate=datetime.utcnow)

    # Sensor / prediction data
    window_index        = Column(Integer, nullable=True)
    ground_truth_class  = Column(String(32), nullable=True)
    predicted_class     = Column(String(32), nullable=False)
    fall_probability    = Column(Float, nullable=False)
    confidence          = Column(Float, nullable=False)

    # Alert state machine
    # States: DETECTED → COUNTDOWN → CANCELLED | CONFIRMED | EXPIRED → ALERTED → ACKNOWLEDGED | NO_RESPONSE
    status              = Column(String(32), default="DETECTED", nullable=False)
    alert_sent_at       = Column(DateTime, nullable=True)
    cancelled_at        = Column(DateTime, nullable=True)
    confirmed_at        = Column(DateTime, nullable=True)
    acknowledged_at     = Column(DateTime, nullable=True)

    # Caregiver info (simulated)
    caregiver_note      = Column(Text, nullable=True)
    is_false_alarm      = Column(Boolean, default=False)

    # Simulated device metadata
    simulated_battery   = Column(Integer, nullable=True)   # 0–100 %
    simulation_source   = Column(String(64), default="SisFall-Enhanced-Test")

    def to_dict(self) -> dict:
        return {
            "id":                  self.id,
            "created_at":          self.created_at.isoformat() if self.created_at else None,
            "updated_at":          self.updated_at.isoformat() if self.updated_at else None,
            "window_index":        self.window_index,
            "ground_truth_class":  self.ground_truth_class,
            "predicted_class":     self.predicted_class,
            "fall_probability":    self.fall_probability,
            "confidence":          self.confidence,
            "status":              self.status,
            "alert_sent_at":       self.alert_sent_at.isoformat() if self.alert_sent_at else None,
            "cancelled_at":        self.cancelled_at.isoformat() if self.cancelled_at else None,
            "confirmed_at":        self.confirmed_at.isoformat() if self.confirmed_at else None,
            "acknowledged_at":     self.acknowledged_at.isoformat() if self.acknowledged_at else None,
            "caregiver_note":      self.caregiver_note,
            "is_false_alarm":      self.is_false_alarm,
            "simulated_battery":   self.simulated_battery,
            "simulation_source":   self.simulation_source,
        }
