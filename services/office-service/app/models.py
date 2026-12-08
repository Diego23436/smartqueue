"""Database models for office services and counters."""

from .extensions import db


class Service(db.Model):
    """A service offered by the office, such as Consultation or Pharmacy."""

    __tablename__ = "services"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    prefix = db.Column(db.String(1), unique=True, nullable=False)
    avg_service_minutes = db.Column(db.Integer, nullable=False, default=5, server_default="5")
    is_open = db.Column(db.Boolean, nullable=False, default=True, server_default=db.true())

    counters = db.relationship("Counter", back_populates="service")


class Counter(db.Model):
    """A service counter in the office."""

    __tablename__ = "counters"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(40), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey("services.id"), nullable=False)
    is_active = db.Column(db.Boolean, nullable=False, default=True, server_default=db.true())

    service = db.relationship("Service", back_populates="counters")
