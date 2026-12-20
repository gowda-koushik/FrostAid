

from sqlalchemy import (
    Column,
    Integer,
    Float,
    String,
    Text,
    DateTime,
    JSON
)
from sqlalchemy.sql import func

from backend.app.database import Base


class EmergencyRequestDB(Base):

    __tablename__ = "emergency_requests"

    id = Column(Integer, primary_key=True, index=True)

    # Location information
    area = Column(String(100), nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    # Household information
    household_size = Column(Integer, nullable=False)
    elderly_count = Column(Integer, default=0)
    children_under_5 = Column(Integer, default=0)

    # Shelter information
    shelter_condition = Column(String(30))
    winter_protection = Column(String(30))

    description = Column(Text)

    # Weather information
    temperature = Column(Float)

    # Rule-based priority analysis
    priority_score = Column(Integer)
    priority = Column(String(30))
    priority_reasons = Column(JSON)

    # Machine learning urgency prediction
    predicted_urgency = Column(String(30))
    ml_confidence = Column(Float)

    # AI analysis results
    nlp_analysis = Column(JSON)
    resource_recommendations = Column(JSON)

    # Response operations management
    response_status = Column(
        String(30),
        nullable=False,
        default="Pending",
        server_default="Pending"
    )

    assigned_team = Column(String(100), nullable=True)

    allocated_resources = Column(
        JSON,
        nullable=False,
        default=dict
    )

    response_notes = Column(Text, nullable=True)

    resolved_at = Column(
        DateTime(timezone=True),
        nullable=True
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # Timestamp
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
