from passlib.context import CryptContext
import os, stripe
from fastapi.responses import JSONResponse
from fastapi import APIRouter, Request, Depends, HTTPException
import stripe, os
from sqlalchemy.orm import Session
from model.user_model import User
from model.payment_model import Payment
from utils import get_db, get_current_user
from dotenv import load_dotenv
from schemas import PaymentCreate


ACCESS_TOKEN_EXPIRE_MINUTES = 30
SECRETE_KEY = 'your_secrete_key_12345'
ALGORITHM = 'HS256'
router = APIRouter(prefix="/stripe", tags=["Stripe"])
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

load_dotenv()


router = APIRouter(prefix="/stripe", tags=["Stripe"])
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


@router.post("/create-checkout-session")
async def create_checkout_session(
    data: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        # Create Payment record
        payment = Payment(
            user_id=current_user.user_id,
            transaction_id=None,
            amount=data.amount,
            payment_method=data.payment_method,
            payment_status=data.payment_status
        )
        db.add(payment)
        db.commit()
        db.refresh(payment)

        # Create Stripe checkout session (hardcode items here or from frontend separately)
        # Example: frontend sends title, price, quantity dynamically in separate array
        line_items = [
            {
                "price_data": {
                    "currency": "inr",
                    "product_data": {"name": "Book Example"},
                    "unit_amount": data.amount * 100,
                },
                "quantity": 1,
            }
        ]

        checkout_session = stripe.checkout.Session.create(
            payment_method_types=["card"],
            line_items=line_items,
            mode="payment",
            success_url=f"http://localhost:8000/stripe/success?payment_id={payment.payment_id}",
            cancel_url=f"http://localhost:8000/stripe/cancel?payment_id={payment.payment_id}",
            metadata={"payment_id": payment.payment_id}
        )

        return {"checkout_url": checkout_session.url}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))





@router.get("/success")
def payment_success(payment_id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.payment_id == payment_id).first()
    if payment:
        return {"message": "Payment completed. Waiting for confirmation via webhook.", "payment_id": payment_id}
    return {"message": "payment not found"}

@router.get("/cancel")
def payment_cancel(payment_id: int, db: Session = Depends(get_db)):
    payment = db.query(Payment).filter(Payment.payment_id == payment_id).first()
    if payment:
        payment.payment_status = "failed"
        db.commit()
        return {"message": "Payment cancelled", "payment_id": payment_id}
    return {"message": "Payment not found"}




@router.post("/webhook")
async def stripe_webhook(request: Request, db: Session = Depends(get_db)):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")
    endpoint_secret = os.getenv("STRIPE_WEBHOOK_SECRET")

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")

    # Handle different event types
    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        payment_id = session["metadata"]["payment_id"]
        payment = db.query(Payment).filter(Payment.payment_id == payment_id).first()
        if payment:
            payment.payment_status = "SUCCESS"                  
            payment.transaction_id = session["payment_intent"] 
            db.commit()

    elif event["type"] == "checkout.session.async_payment_failed":
        session = event["data"]["object"]
        payment_id = session["metadata"]["payment_id"]
        payment = db.query(Payment).filter(Payment.payment_id == payment_id).first()
        if payment:
            payment.payment_status = "FAILED"
            db.commit()

    # Can handle more events like 'payment_intent.payment_failed', refunds etc.

    return JSONResponse(status_code=200, content={"message": "success"})