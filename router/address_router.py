from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db import get_db
from model.user_model import User
from utils import get_current_user
from model.address_model import Address
from schemas import AddressCreate, AddressOut, AddressDelete
from typing import List

router = APIRouter(prefix="/address", tags=["Address"])

@router.post("/create")
def address_cerate(data: AddressCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    address = Address(
        user_id = data.user_id,
        streetAddress = data.streetAddress,
        city = data.city,
        state = data.state,
        postal = data.postal,
        country = data.country
    )
    db.add(address)
    db.commit()
    db.refresh(address)
    return address



@router.get("/view", response_model=List[AddressOut])
def address_view(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    addresses = db.query(Address).filter(Address.user_id == current_user.user_id).all()
    return addresses


@router.delete("/delete/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_address = db.query(Address).filter(Address.address_id == address_id, Address.user_id == current_user.user_id).first()
    
    if not db_address:
        raise HTTPException(status_code=404, detail="Address id not found..")
    
    db.delete(db_address)
    db.commit()
    return {"message": f"This Address id : {address_id} successfully deleted"}