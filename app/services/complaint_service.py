from datetime import datetime, timedelta, timezone
from uuid import uuid4
from app.database.db import SessionLocal 
from app.database.models import Complaint, Customer,ComplaintEvent 

VALID_STATUSES = {
    "OPEN",
    "IN_PROGRESS",
    "WAITING_FOR_CUSTOMER",
    "RESOLVED",
    "REJECTED",
    "CLOSED",
}

def generate_complaint_id():
    """Generate a unique complaint ID."""
    year = datetime.now(timezone.utc).year
    return f"CMP-{year}-{uuid4().hex[:8].upper()}"

# print(generate_complaint_id())

def register_complaint(customer_id: int,product_name: str,description: str,category: str,confirmed: bool = False):
    """Register a complaint after explicit customer confirmation."""
    if not confirmed:
        return {"success": False, "message": "Customer confirmation is required."}
    
    if not all([
        product_name.strip(),
        description.strip(),
        category.strip()
    ]):
        return {"success": False, "message": "All complaint fields are required."}

    with SessionLocal() as db:
        try: 
            customer = db.get(Customer, customer_id)

            if customer is None:
                return {"success": False, "message": "Customer not found."}
            
            cutoff = datetime.now(timezone.utc) - timedelta(minutes=10)
            duplicate = db.query(Complaint).filter(
                Complaint.customer_id == customer_id,
                Complaint.product_name == product_name.strip(),
                Complaint.description == description.strip(),
                Complaint.status.in_([
                    "OPEN",
                    "IN_PROGRESS",
                    "WAITING_FOR_CUSTOMER"
                ]),
                Complaint.created_at >= cutoff
            ).first()

            if duplicate:
                return {
                    "success": False,
                    "message": "A similar active complaint was recently registered.",
                    "complaint_id": duplicate.complaint_id
                }

            complaint = Complaint(
                complaint_id=generate_complaint_id(),
                customer_id=customer_id,
                product_name=product_name.strip(),
                description=description.strip(),
                category=category.strip(),
                status="OPEN"
            )
            db.add(complaint)
            db.flush()

            event = ComplaintEvent(
                complaint_id=complaint.complaint_id,
                old_status=None,
                new_status="OPEN",
                remarks="Complaint registered."
            )
            db.add(event)
            db.commit()

            return {
                "success": True,
                "message": "Complaint registered successfully.",
                "complaint_id": complaint.complaint_id,
                "status": complaint.status
            }
        except Exception:
            db.rollback()
            raise

def get_complaint_status(complaint_id: str, customer_id: int):
    """Get the status of a complaint belonging to a customer."""
    with SessionLocal() as db:
        complaint = db.query(Complaint).filter(
            Complaint.complaint_id == complaint_id,
            Complaint.customer_id == customer_id
        ).first()

        if complaint is None:
            return {"success": False, "message": "Complaint not found."}

        return {
            "success": True,
            "complaint_id": complaint.complaint_id,
            "status": complaint.status
        }

def get_complaint_details(complaint_id: str, customer_id: int):
    """Retrieve complete complaint details."""
    with SessionLocal() as db:
        complaint = db.query(Complaint).filter(
            Complaint.complaint_id == complaint_id,
            Complaint.customer_id == customer_id
        ).first()

        if complaint is None:
            return {"success": False, "message": "Complaint not found."}
        
        return {
            "success": True,
            "complaint_id": complaint.complaint_id,
            "product_name": complaint.product_name,
            "description": complaint.description,
            "category": complaint.category,
            "status": complaint.status,
            "created_at": str(complaint.created_at),
            "updated_at": str(complaint.updated_at)
        }

def get_customer_complaints(customer_id: int):
    """Retrieve all complaints submitted by a customer."""
    with SessionLocal() as db:

        complaints = db.query(Complaint).filter(
            Complaint.customer_id == customer_id
        ).order_by(Complaint.created_at.desc()).all()

        return {
            "success": True,
            "complaints": [
                {
                    "complaint_id": item.complaint_id,
                    "product_name": item.product_name,
                    "category": item.category,
                    "status": item.status,
                    "created_at": str(item.created_at)
                }
                for item in complaints
            ]
        }

def update_complaint_status(
    complaint_id: str,
    new_status: str,
    remarks: str = None
):
    """Update a complaint's status and record the change."""

    new_status = new_status.strip().upper()

    if new_status not in VALID_STATUSES:
        return {
            "success": False,
            "message": "Invalid complaint status."
        }

    with SessionLocal() as db:
        try:
            complaint = db.query(Complaint).filter(
                Complaint.complaint_id == complaint_id
            ).first()

            if complaint is None:
                return {"success": False, "message": "Complaint not found."}
            old_status = complaint.status
            if old_status == new_status:
                return {
                    "success": True,
                    "message": "Complaint already has this status.",
                    "status": old_status
                }
            complaint.status = new_status
            complaint.updated_at = datetime.now(timezone.utc)
            event = ComplaintEvent(
                complaint_id=complaint_id,
                old_status=old_status,
                new_status=new_status,
                remarks=remarks
            )
            db.add(event)
            db.commit()
            return {
                "success": True,
                "message": "Complaint status updated.",
                "complaint_id": complaint_id,
                "old_status": old_status,
                "new_status": new_status
            }
        except Exception:
            db.rollback()
            raise

def get_complaint_history(complaint_id: str, customer_id: int):
    """Retrieve status history for a customer's complaint."""
    with SessionLocal() as db:
        complaint = db.query(Complaint).filter(
            Complaint.complaint_id == complaint_id,
            Complaint.customer_id == customer_id
        ).first()
        if complaint is None:
            return {"success": False, "message": "Complaint not found."}
        events = db.query(ComplaintEvent).filter(
            ComplaintEvent.complaint_id == complaint_id
        ).order_by(ComplaintEvent.created_at.asc()).all()
        return {
            "success": True,
            "complaint_id": complaint_id,
            "history": [
                {
                    "old_status": event.old_status,
                    "new_status": event.new_status,
                    "remarks": event.remarks,
                    "created_at": str(event.created_at)
                }
                for event in events
            ]
        }