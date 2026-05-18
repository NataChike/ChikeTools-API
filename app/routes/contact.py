from fastapi import APIRouter
from app.models.contact_request import ContactRequest
from app.models.contact_response import ContactResponse
from app.services.email_service import send_contact_email

router = APIRouter()

@router.post("/api/contact", response_model=ContactResponse)
def create_contact(contact: ContactRequest):
    return send_contact_email(contact)