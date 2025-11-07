from sqlalchemy import  Integer, Column, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from db import base
from datetime import datetime

class Review(base):
    __tablename__ = "reviews"
    
    review_id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("bookstore.book_id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    detail = Column(String, nullable=False)
    rating = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    book = relationship("BookStore", back_populates="reviews")
    user = relationship("User", back_populates="reviews")