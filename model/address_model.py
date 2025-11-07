from sqlalchemy import  Integer, Column, String, ForeignKey
from sqlalchemy.orm import relationship
from db import base


class Address(base):
    __tablename__ = "address"
    
    address_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    streetAddress = Column(String, nullable=False)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    postal = Column(Integer, nullable=False)
    country = Column(String, nullable=False)
    
    user = relationship("User", back_populates="address")
    purchase = relationship("Purchase", back_populates="address")