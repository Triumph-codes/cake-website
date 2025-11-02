# app/routers/checkout.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from urllib.parse import quote
from decimal import Decimal

from .. import database
from ..models import schemas

# Initialize the API router
router = APIRouter(
    tags=["Checkout"]
)

# Dependency to get a database session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Endpoint to handle cart and generate WhatsApp link
@router.post("/checkout/whatsapp")
def create_whatsapp_checkout_link(cart: schemas.Cart, db: Session = Depends(get_db)):
    whatsapp_number = "+2348164074185"

    if not cart.items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    order_summary = "Hello, I would like to place an order for the following cakes:\n\n"
    total_price = Decimal(0)
    
    # A flag to check if any items have specifications
    has_specifications = False

    for item in cart.items:
        cake = db.query(database.Cake).filter(database.Cake.id == item.cake_id).first()
        if not cake:
            raise HTTPException(status_code=404, detail=f"Cake with ID {item.cake_id} not found")
        
        item_price = cake.price * item.quantity
        order_summary += f"- {item.quantity}x {cake.name} (ID: {cake.id}) - ${item_price:.2f}\n"

        # Add specifications and set the flag

        if item.selected_flavor:
            message_text += f"  - Flavor: {item.selected_flavor}\n"
        if item.selected_fondant:
            message_text += f"  - Fondant: {item.selected_fondant}\n"
        if item.selected_filling:
            message_text += f"  - Filling: {item.selected_filling}\n"

        if item.specifications:
            order_summary += f"  Specifications: {item.specifications}\n"
            has_specifications = True

        total_price += item_price

    order_summary += f"\nTotal: ${total_price}"
    
    # Add the message about extra charges if specifications were included
    if has_specifications:
        order_summary += "\n\nNote: Please be aware that modifications to your order may incur additional charges, which will be finalized with you before your order is confirmed."

    encoded_message = quote(order_summary)
    whatsapp_url = f"https://wa.me/{whatsapp_number}?text={encoded_message}"
    
    return {"message": "WhatsApp link created successfully.", "whatsapp_url": whatsapp_url}
