from .database import Base
from sqlalchemy import Integer, Column, String, DateTime, func
class User (Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True)
    full_name =  Column(String(150), nullable=False)
    email =  Column(String(255), unique=True, nullable=False)
    password_hash =  Column(String(255), nullable=False)
    created_at = Column(DateTime, default=func.now(),nullable=False)
