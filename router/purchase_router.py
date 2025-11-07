from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from db import get_db
from model.user_model import User
from utils import get_current_user, get_current_admin
from model.purchase_model import Purchase, PurchaseItem
from schemas import PurchaseCreate, PurchaseItemCreate, PurchaseItemOut, PurchaseOut
from typing import List



router = APIRouter(prefix="/purchase", tags=["Purchase"])


@router.post("/create", response_model=PurchaseOut)
def create_purchase(
    data: PurchaseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    purchase = Purchase(
        user_id=current_user.user_id,
        address_id=data.address_id,
        payment_id=data.payment_id,
        total_price=data.total_price
    )
    db.add(purchase)
    db.flush()  # get purchase_id before adding items

    for item_data in data.items:
        item = PurchaseItem(
            purchase_id=purchase.purchase_id,
            book_id=item_data.book_id,
            quantity=item_data.quantity,
            price=item_data.price
        )
        db.add(item)

    db.commit()
    db.refresh(purchase)
    return purchase



@router.get("/view", response_model=List[PurchaseOut])
def purchase_data_view(current_admin: User = Depends(get_current_admin), db: Session = Depends(get_db)):
    purchase = db.query(Purchase).all()
    return purchase