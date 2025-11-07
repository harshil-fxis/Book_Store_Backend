from fastapi import APIRouter, HTTPException
from utils import generate_invoice_pdf
from model.purchase_model import Purchase
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from fastapi.responses import FileResponse
from schemas import PurchaseIdRequest


router = APIRouter(prefix="/pdf", tags=["PDF"])


@router.post("/send-invoice/")
async def send_invoice_demo(payload: PurchaseIdRequest, db: Session = Depends(get_db)):
    purchase_id = payload.purchase_id
    order = db.query(Purchase).get(purchase_id)
    if not order:
        raise HTTPException(status_code=404, detail="Purchase not found")

    pdf_path = generate_invoice_pdf(order)

    # Optionally send email (if you want)
    # await send_invoice_email("customer@example.com", pdf_path)

    return FileResponse(pdf_path, media_type="application/pdf", filename=f"invoice_{purchase_id}.pdf")