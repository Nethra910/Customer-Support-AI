
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
    Text
)
from sqlalchemy.orm import relationship

from app.database.db import Base


# Customer table
class Customer(Base):

    __tablename__ = "customers"
    customer_id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    phone = Column(String(20), nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
    complaints = relationship(
        "Complaint",
        back_populates="customer"
    )


# Complaint table
class Complaint(Base):

    __tablename__ = "complaints"
    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(String(30), unique=True, nullable=False)
    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )
    product_name = Column(String(150), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(50), nullable=False)
    status = Column(
        String(30),
        default="OPEN",
        nullable=False
    )
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('OPEN', 'IN_PROGRESS', "
            "'WAITING_FOR_CUSTOMER', 'RESOLVED', "
            "'REJECTED', 'CLOSED')",
            name="valid_complaint_status"
        ),
    )

    customer = relationship(
        "Customer",
        back_populates="complaints"
    )

    events = relationship(
        "ComplaintEvent",
        back_populates="complaint"
    )


# Complaint history table
class ComplaintEvent(Base):

    __tablename__ = "complaint_events"
    event_id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(
        String(30),
        ForeignKey("complaints.complaint_id"),
        nullable=False
    )
    old_status = Column(String(30), nullable=True)
    new_status = Column(String(30), nullable=False)
    remarks = Column(Text, nullable=True)
    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    complaint = relationship(
        "Complaint",
        back_populates="events"
    )
