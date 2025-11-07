from sqlalchemy import  Integer, Column, ForeignKey, Table
from sqlalchemy.orm import relationship
from db import base


booking_cart = Table(
    "booking_cart",
    base.metadata,
    Column("booking_id",ForeignKey("booking.booking_id"), primary_key=True),
    Column("cart_id", ForeignKey("cart.cart_id"), primary_key=True)
)
class Cart(base):
    __tablename__ = "cart"
    
    cart_id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("bookstore.book_id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    price = Column(Integer, nullable=False)
    
    book = relationship("BookStore", back_populates="cart")
    user = relationship("User", back_populates="cart")
    # booking = relationship("Booking",secondary=booking_cart, back_populates="carts")
    
    