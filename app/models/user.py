from sqlalchemy import Column, Integer, String
from app.core.db import Base
from sqlalchemy import Date
from sqlalchemy import Boolean
from app.models.base import TimestampMixin, UserTrackingMixin
# from sqlalchemy.orm import relationship

class User(Base, TimestampMixin, UserTrackingMixin):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=True)
    last_name = Column(String(50), nullable=True)
    country = Column(String(50), nullable=True)
    phone = Column(String(20), nullable=True)
    date_of_birth = Column(Date, nullable=True)
    email = Column(String, unique=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)

    # posts = relationship("Post", back_populates="owner")