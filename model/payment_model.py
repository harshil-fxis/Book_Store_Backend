from sqlalchemy import  Integer, Column, String, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from db import base
from datetime import datetime
import enum


class Payment_Method(str, enum.Enum):
    cash = "cash"
    card = "card"
    upi = "ppi"  
  
class Payment_Status(str, enum.Enum):
    PENDING = "pending"
    SUCCESS = "success"
    CANCEL = "cancel"
    
    
class Payment(base):
    __tablename__ = "payment"
    
    payment_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    
    transaction_id = Column(String, nullable=True)
    amount = Column(Integer, nullable=False)
    
    payment_method = Column(Enum(Payment_Method), nullable=False)
    payment_status = Column(Enum(Payment_Status), default=Payment_Status.PENDING)
    create_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="payment")
    # booking = relationship("Booking", back_populates="payment")
    purchase = relationship("Purchase", back_populates="payment")