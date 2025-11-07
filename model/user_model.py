from sqlalchemy import  Integer, Column, String
from sqlalchemy.orm import relationship
from db import base

class User(base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    role = Column(String, default='User')
    
    reviews = relationship("Review", back_populates="user")
    wishlist_items = relationship("WishListItem", back_populates="user")
    folders = relationship("WishListFolder", back_populates="user")
    cart = relationship("Cart", back_populates="user")
    # booking = relationship("Booking", back_populates="user")
    payment = relationship("Payment", back_populates="user")
    address = relationship("Address", back_populates="user")
    purchase = relationship("Purchase", back_populates="user")
