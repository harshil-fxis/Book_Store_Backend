from sqlalchemy import  Integer, Column, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from db import base
from datetime import datetime




class Purchase(base):
    __tablename__ = "purchase"

    purchase_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    address_id = Column(Integer, ForeignKey("address.address_id"), nullable=False)
    payment_id = Column(Integer, ForeignKey("payment.payment_id"), nullable=False)
    total_price = Column(Integer, nullable=False)
    purchased_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="purchase")
    address = relationship("Address", back_populates="purchase")
    payment = relationship("Payment", back_populates="purchase")
    items = relationship("PurchaseItem", back_populates="purchase", cascade="all, delete")



class PurchaseItem(base):
    __tablename__ = "purchase_item"

    item_id = Column(Integer, primary_key=True, index=True)
    purchase_id = Column(Integer, ForeignKey("purchase.purchase_id"), nullable=False)
    book_id = Column(Integer, ForeignKey("bookstore.book_id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Integer, nullable=False)

    purchase = relationship("Purchase", back_populates="items")
    book = relationship("BookStore", back_populates="items")