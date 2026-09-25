from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database import Base
from datetime import datetime, timezone


class User(Base):
    __tablename__= "users"

    id = Column(Integer, index=True, primary_key=True)
    username = Column(String, index=True, unique=True)
    email = Column(String, index=True, unique=True)
    password_hash = Column(String)
    created_at  = Column(DateTime, default=datetime.now(timezone.utc))
