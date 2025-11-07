from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from model.user_model import User
from schemas import PurchaseOut, PurchaseItemOut
from model.purchase_model import Purchase, PurchaseItem
from utils import get_current_user
from typing import List


router = APIRouter(prefix="/history", tags=["History"])

@router.get("/view", response_model=List[PurchaseOut])
def get_history(current_user : User = Depends(get_current_user), db: Session = Depends(get_db)):
    history = db.query(Purchase).filter(Purchase.user_id == current_user.user_id).all()
    if not history:
        raise HTTPException(status_code=404, detail="No Purchase History Found...")
    result = []
    for h in history:
        items = [PurchaseItemOut(
            
            purchase_id = item.purchase_id,
            item_id = item.item_id,
            book_id= item.book_id,
            quantity= item.quantity,
            price= item.price
            
            )for item in h.items]
        result.append(PurchaseOut(
            purchase_id= h.purchase_id,
            user_id= h.user_id,
            total_price= h.total_price,
            payment_id= h.payment_id,
            address_id= h.address_id,
            purchased_at= h.purchased_at,
            items= items
        ))
        
    return result


# @router.get("/view", response_model=List[PurchaseOut])
# def get_history(current_user : User = Depends(get_current_user), db: Session = Depends(get_db)):
#     history = db.query(Purchase).filter(Purchase.user_id == current_user.user_id).all()
#     if not history:
#         raise HTTPException(status_code=404, detail="No Purchase History Found...")
#     result = []
#     for h in history:
#         result.append({
#             "booking_id": h.booking_id,
#             "user_id": h.user_id,
#             "total_price": h.total_price,
#             "cart_id": [c.cart_id for c in h.carts],
#         })
#     return result