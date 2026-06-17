from sqlalchemy import Column, Integer, String
from app.database import Base


class Volunteer(Base):
    __tablename__ = "volunteers"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    email = Column(String, unique=True)
    phone = Column(String)
    skills = Column(String)
    experience = Column(String)