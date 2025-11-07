from sqlalchemy import  Integer, Column, String, Float, ForeignKey, DateTime, Enum, Boolean, Table
from sqlalchemy.orm import relationship
from db import base
from datetime import datetime
import enum



class CategoryEnum(str, enum.Enum):
    horror = "Horror"
    sci_Fi = "Sci-Fi"
    romance = "Romance"
    history = "History"
    adventure = "Adventure"
    fantasy = "fantasy"
    personal_development = "personal_development"
    self_help = "self_help"

class BookStore(base):
    __tablename__ = 'bookstore'

    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable = False)
    author_name = Column(String, nullable = False)
    rating = Column(Float, nullable = False)
    price = Column(Integer, nullable=False)
    
    cover_photo = Column(String, nullable=False)
    categories = Column(Enum(CategoryEnum), nullable=False)
    stock = Column(Integer, nullable=False)
    description = Column(String, nullable=False)
    publish_year = Column(Integer, nullable=False)
    
    reviews = relationship("Review", back_populates="book", cascade="all, delete-orphan")
    wishlist_items = relationship("WishListItem", back_populates="book")
    cart = relationship("Cart", back_populates="book")
    items = relationship("PurchaseItem", back_populates="book")