from sqlalchemy import  Integer, Column, String, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
from db import base
from datetime import datetime
from model.bookstore_model import BookStore

class WishListFolder(base):
    __tablename__ = "wishlist_folder"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    name = Column(String, nullable=True) 
    is_default = Column(Boolean, default=False)
    create_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="folders")
    items = relationship("WishListItem", back_populates="folder", cascade="all, delete-orphan")
    
class WishListItem(base):
    __tablename__ = "wishlist_items"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    folder_id = Column(Integer, ForeignKey("wishlist_folder.id"), nullable=False)
    book_id = Column(Integer, ForeignKey(BookStore.book_id), nullable=False)
    added_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="wishlist_items")
    folder = relationship("WishListFolder", back_populates="items")
    book = relationship("BookStore", back_populates="wishlist_items")