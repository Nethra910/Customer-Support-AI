from app.services.complaint_service import (
    register_complaint,
    get_complaint_status,
    get_complaint_details,
    get_customer_complaints,
    update_complaint_status,
    get_complaint_history
)

CUSTOMER_ID = 1

# 1. Register a complaint
result = register_complaint(
    customer_id=CUSTOMER_ID,
    product_name="Wireless Headphones",
    description="Left side is not working.",
    category="PRODUCT_ISSUE",
    confirmed=True
)
print("\nREGISTER COMPLAINT:")
print(result)

# Stop if registration did not create a new complaint.
if result["success"] and "complaint_id" in result:
    complaint_id = result["complaint_id"]

    # 2. Get complaint status
    print("\nCOMPLAINT STATUS:")
    print(get_complaint_status(complaint_id, CUSTOMER_ID))

    # 3. Get complaint details
    print("\nCOMPLAINT DETAILS:")
    print(get_complaint_details(complaint_id, CUSTOMER_ID))

    # 4. Get all customer complaints
    print("\nCUSTOMER COMPLAINTS:")
    print(get_customer_complaints(CUSTOMER_ID))

    # 5. Update complaint status
    print("\nUPDATE STATUS:")
    print(update_complaint_status(
        complaint_id,
        "IN_PROGRESS",
        "Support team is investigating."
    ))

    # 6. Get complaint history
    print("\nCOMPLAINT HISTORY:")
    print(get_complaint_history(complaint_id, CUSTOMER_ID))
