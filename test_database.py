
from uuid import uuid4
from datetime import datetime, timezone

from app.database.db import engine, SessionLocal, Base
from app.database.models import Customer, Complaint, ComplaintEvent
from sqlalchemy import select
# Create all database tables
Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")

# Create a database session
# db = SessionLocal()
"""
try:
    # Create a customer
    customer = Customer(
        name="Rahul",
        email="rahul@example.com",
        phone="9876543210"
    )

    db.add(customer)
    db.flush()

    # Generate a unique complaint ID
    complaint_id = (
        f"CMP-{datetime.now(timezone.utc).year}-{uuid4().hex[:8].upper()}"
    )

    # Create a complaint
    complaint = Complaint(
        complaint_id=complaint_id,
        customer_id=customer.customer_id,
        product_name="Wireless Headphones",
        description="The left side is not working.",
        category="PRODUCT_ISSUE",
        status="OPEN"
    )

    db.add(complaint)
    db.flush()

    # Record initial complaint event
    event = ComplaintEvent(
        complaint_id=complaint.complaint_id,
        old_status=None,
        new_status="OPEN",
        remarks="Complaint registered."
    )

    db.add(event)

    # Save all changes
    db.commit()

    print("\nCustomer created:", customer.name)
    print("Complaint ID:", complaint.complaint_id)
    print("Complaint Status:", complaint.status)

except Exception:
    db.rollback()
    raise

finally:
    db.close()
"""

with SessionLocal() as session:
    statement = select(Customer)
    results = session.scalars(statement).all()
    print("\nAll Customers:")
    for result in results:
        print(f"Customer ID: {result.customer_id}, Name: {result.name}, Email: {result.email}")
    print("\n\n\n")

    statement = select(Complaint)
    results = session.scalars(statement).all()
    print("\nAll Complaints:")
    for result in results:
        print(f"Complaint ID: {result.complaint_id}, Product: {result.product_name}, Status: {result.status}")

