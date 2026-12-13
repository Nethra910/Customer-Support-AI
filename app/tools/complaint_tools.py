from langchain_core.tools import tool 

from app.services.complaint_service import (
    get_complaint_status as fetch_status,
    get_complaint_details as fetch_details,
    get_customer_complaints as fetch_customer_complaints,
    get_complaint_history as fetch_history
)

def create_customer_tools(authenticated_customer_id: int):
    """
    Create tools scoped to the authenticated customer.

    The customer ID is supplied by the trusted backend,
    not by the AI model.
    """

    @tool 
    def get_complaint_status(complaint_id: str):
        """Check the status of one of the customer's complaints."""
        return fetch_status(
            complaint_id,
            authenticated_customer_id
        )
    
    @tool 
    def get_complaint_details(complaint_id: str):
        """Retrieve details of one of the customer's complaints."""

        return fetch_details(
            complaint_id,
            authenticated_customer_id
        )
    
    @tool 
    def get_my_complaints():
        """Retrieve all complaints belonging to the authenticated customer."""

        return fetch_customer_complaints(
            authenticated_customer_id
        )
    
    @tool
    def get_complaint_history(complaint_id: str):
        """Retrieve the status history of a customer's complaint."""

        return fetch_history(
            complaint_id,
            authenticated_customer_id
        )

    return [
        get_complaint_status,
        get_complaint_details,
        get_my_complaints,
        get_complaint_history
    ]